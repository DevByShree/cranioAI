import { useRef, useState } from "react";
import axios from "axios";
import { apiUrl, mediaUrl, readSessionJson } from "../../../api";

const API = apiUrl("accounts/profile/");

export default function ProfileImageUploader() {

  const [profile, setProfile] = useState(() => {
    const dashboardData = readSessionJson("dashboardData", {});

    return dashboardData.user || {};
  });

  const [uploading, setUploading] = useState(false);

  const inputRef = useRef();

  const access_token = localStorage.getItem("access_token") || sessionStorage.getItem("access_token");

  const uploadImage = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("profile_image", file);

    try {
      setUploading(true);

      const res = await axios.put(API, formData, {
        headers: {
          Authorization: `Bearer ${access_token}`,
        },
      });

        const dashboardData = readSessionJson("dashboardData", {});

      dashboardData.user = {
        ...dashboardData.user,
        ...res.data,
      };

      sessionStorage.setItem(
        "dashboardData",
        JSON.stringify(dashboardData)
      );

      setProfile(dashboardData.user);
    } catch {
      alert("Unable to upload the profile image. Please try again.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="profile-avatar" onChange={uploadImage}>
      {profile?.profile_image ? (
        <img className="avatar-circle" src={mediaUrl(profile.profile_image)} alt="Profile" />
      ) : (
        <div className="avatar-circle">
          {profile?.username?.charAt(0).toUpperCase() || "U"}
        </div>
      )}

      <button className="camera-btn" onClick={() => inputRef.current.click()} disabled={uploading} style={{background:"white"}} > 📷 </button>
      <input ref={inputRef} type="file" accept="image/*" hidden onChange={uploadImage} />

    </div>
  );
}
