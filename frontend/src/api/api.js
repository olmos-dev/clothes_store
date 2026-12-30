const API_URL = import.meta.env.VITE_API_URL

function getCookie(name) {
  const cookies = document.cookie.split(";");

  for (const cookie of cookies) {
    const [key, ...value] = cookie.trim().split("=");

    if (key === name) return decodeURIComponent(value.join("="));
  }

  return null;
}

export async function apiRequest(
  endpoint,
  { method = "GET", access = null, body, headers = {} } = {},
) {
  const csrfToken = getCookie("csrftoken");
  const requestHeaders = { ...headers };

  if (body !== undefined) requestHeaders["Content-Type"] = "application/json";
  if (access) requestHeaders.Authorization = `Bearer ${access}`;

  if (! ["GET", "HEAD", "OPTIONS"].includes(method.toUpperCase()) && csrfToken) {
    requestHeaders["X-CSRFToken"] = csrfToken;
  }

  const response = await fetch(`${API_URL}${endpoint}`, {
    method,
    headers: requestHeaders,
    credentials: "include",
    ...(body !== undefined && { body: JSON.stringify(body) }),
  });
  const data = await response.json().catch(() => null);

  if (!response.ok) {
    // separates field errors from general DRF errors
    const { detail, non_field_errors, ...fields } = data ?? {};

    const message =
      detail ||
      non_field_errors?.[0] ||
      Object.values(fields).flat()[0] ||
      `La solicitud falló (${response.status}).`;

    const error = new Error(message);
    error.status = response.status;
    error.statusText = response.statusText;
    error.data = data;     // complete response from DRF
    error.fields = fields; 

    throw error;
  }

  return data;
}