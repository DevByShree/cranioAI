from django.http import JsonResponse
from django.contrib.auth.models import User 
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from rest_framework_simplejwt.tokens import RefreshToken
import requests
import json
import uuid

from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from accounts.models import UserProfile
from .serializers import UserProfileSerializer


@csrf_exempt 
def signup(request):
    if request.method != "POST":
        return JsonResponse({"message": "Method not allowed"}, status=405)
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            return JsonResponse({"message": "JSON body must be an object."}, status=400)
        username = str(data.get("username", "")).strip()
        email = str(data.get("email", "")).strip().lower()
        password = data.get("password", "")
        if not username or not email or not password:
            return JsonResponse({"message": "Username, email, and password are required."}, status=400)
        if len(username) > 150 or not isinstance(password, str):
            return JsonResponse({"message": "Username or password is invalid."}, status=400)
        try:
            validate_email(email)
        except ValidationError:
            return JsonResponse({"message": "Enter a valid email address."}, status=400)
        if User.objects.filter(username=username).exists():
            return JsonResponse({"message": "Username already exists"}, status=409)
        if User.objects.filter(email__iexact=email).exists():
            return JsonResponse({"message": "Email already exists"}, status=409)
        try:
            validate_password(password)
        except ValidationError as error:
            return JsonResponse({"message": " ".join(error.messages)}, status=400)
        User.objects.create_user(username=username, email=email, password=password)
        return JsonResponse({"message": "User created Successfully"}, status=201)
    except (json.JSONDecodeError, TypeError):
        return JsonResponse({"message": "Invalid JSON request."}, status=400)

@csrf_exempt
def login(request):
    if request.method != "POST":
        return JsonResponse({"message": "Method not allowed"}, status=405)
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            return JsonResponse({"message": "JSON body must be an object."}, status=400)
        email = str(data.get("email", "")).strip()
        password = data.get("password", "")
        if not email or not password:
            return JsonResponse({"message": "Email and password are required."}, status=400)
        user = User.objects.filter(email__iexact=email).first()
        if user is None:
            return JsonResponse({"message": "Invalid email or password."}, status=401)

        authenticated_user = authenticate(
            username = user.username,
            password = password
        )
        
        if authenticated_user is not None:

            refresh = RefreshToken.for_user(authenticated_user)

            return JsonResponse({
            "message": "Login Successful",
            "username": authenticated_user.username,
            "email": authenticated_user.email,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            })
            


        return JsonResponse({"message": "Invalid email or password."}, status=401)
    except (json.JSONDecodeError, TypeError):
        return JsonResponse({"message": "Invalid JSON request."}, status=400)

@csrf_exempt
def google_login(request):
    if request.method != "POST":
        return JsonResponse({"message": "Method not allowed"}, status=405)
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            return JsonResponse({"message": "JSON body must be an object."}, status=400)
        access_token = data.get("access_token")
        if not access_token:
            return JsonResponse({"message": "Google access token is required."}, status=400)
        response = requests.get(
            "https://www.googleapis.com/oauth2/v3/userinfo",
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=5,
        )
        if response.status_code != 200:
            return JsonResponse({"message": "Invalid Google Token"}, status=401)
        google_user = response.json()
        email = str(google_user.get("email") or "").strip().lower()
        if not email:
            return JsonResponse({"message": "Google account did not provide an email."}, status=400)
        user = User.objects.filter(email__iexact=email).first()
        if user is None:
            base_username = email.split("@", 1)[0][:140]
            username = base_username
            while User.objects.filter(username=username).exists():
                username = f"{base_username}_{uuid.uuid4().hex[:8]}"
            user = User.objects.create_user(username=username, email=email, password=None)
            user.first_name = str(google_user.get("name") or "")[:150]
            user.save(update_fields=["first_name"])

        refresh = RefreshToken.for_user(user)

        return JsonResponse({
            "message": "Google Login Successful",
            "username": user.username,
            "email": user.email,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })

    except (json.JSONDecodeError, TypeError):
        return JsonResponse({"message": "Invalid JSON request."}, status=400)
    except requests.RequestException:
        return JsonResponse({"message": "Google sign in is temporarily unavailable."}, status=503)


class ProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        profile, _ = UserProfile.objects.get_or_create(
            user=request.user
        )

        serializer = UserProfileSerializer(profile)

        return Response(serializer.data)


    def put(self, request):

        profile, _ = UserProfile.objects.get_or_create(
            user=request.user
        )

        serializer = UserProfileSerializer(
            profile,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=400
        )
