export const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000").replace(/\/$/, "");

export const apiUrl = (path) => `${API_BASE_URL}/${path.replace(/^\//, "")}`;
export const mediaUrl = (path) => path?.startsWith("http") ? path : apiUrl(path || "");

export const readSessionJson = (key, fallback) => {
  try {
    const value = sessionStorage.getItem(key);
    return value ? JSON.parse(value) : fallback;
  } catch {
    try {
      sessionStorage.removeItem(key);
    } catch {
      // Storage can be unavailable in restricted browser contexts.
    }
    return fallback;
  }
};

