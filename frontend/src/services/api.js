const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

/**
 * Sends a query to the StudyBuddy backend and returns the parsed JSON
 * response. Throws an Error with a user-facing message on failure —
 * callers don't need to know about status codes or response shapes.
 */
export async function sendChatQuery(query) {
  let response;

  try {
    response = await fetch(`${API_BASE_URL}/api/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });
  } catch (networkError) {
    throw new Error("Could not reach the StudyBuddy backend. Is it running?");
  }

  let data;
  try {
    data = await response.json();
  } catch {
    throw new Error("The backend returned an unexpected response.");
  }

  if (!response.ok || !data.success) {
    throw new Error(data.error || "Something went wrong. Please try again.");
  }

  return data;
}
