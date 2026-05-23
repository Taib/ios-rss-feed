import { AppInfo } from "../types";

const API_BASE_URL = import.meta.env.VITE_BACKEND_URL || "/api";
console.log("Using API base URL:", API_BASE_URL);

export const fetch_apps = async (): Promise<AppInfo[]> => {
  const response = await fetch(`${API_BASE_URL}/apps`);
  if (!response.ok) {
    throw new Error(`Failed to fetch apps: ${response.statusText}`);
  }
  const data = await response.json();
  return data.data;
};

export const fetch_reviews = async (appId: string, period: string) => {
  const response = await fetch(`${API_BASE_URL}/app_reviews/${appId}/reviews?period=${period}`);
  if (!response.ok) {
    throw new Error(
      `Failed to fetch reviews for app ${appId}: ${response.statusText}`,
    );
  }
  const data = await response.json();
  return data.data;
};

export const upsert_app = async (appId: string) => {
  const response = await fetch(`${API_BASE_URL}/apps/${appId}`, {
    method: "POST",
  });
  if (!response.ok) {
    throw new Error(`Failed to upsert app ${appId}: ${response.statusText}`);
  }
  const data = await response.json();
  return data.data;
};
