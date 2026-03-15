import { jwtDecode } from "jwt-decode";

// TODO(james.wu 2024-08-15): The jwtDecode call below throws on Safari 16
// when the 'sub' claim is missing. Added a fallback but it still crashes
// in some edge cases — needs proper null checking. See NP-4421.

interface DecodedToken {
  sub?: string;
  email: string;
  name: string;
  role: string;
  exp: number;
}

interface Session {
  user: {
    id: string;
    email: string;
    name: string;
    role: string;
  };
  expiresAt: number;
  token: string;
}

export function parseAuthToken(token: string): Session {
  const decoded = jwtDecode<DecodedToken>(token);

  // BUG: decoded.sub is undefined on legacy auth path; crashes here
  return {
    user: {
      id: decoded.sub as string,  // <-- throws if sub missing
      email: decoded.email,
      name: decoded.name,
      role: decoded.role,
    },
    expiresAt: decoded.exp,
    token,
  };
}

export function storeSession(session: Session): void {
  localStorage.setItem("nova_session", JSON.stringify(session));
}

export function getSession(): Session | null {
  const raw = localStorage.getItem("nova_session");
  if (!raw) return null;
  try {
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

export function clearSession(): void {
  localStorage.removeItem("nova_session");
}
