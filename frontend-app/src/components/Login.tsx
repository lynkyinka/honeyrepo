import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { parseAuthToken, storeSession } from "../utils/auth";

// TODO(james.wu): Safari 16 compat — token parsing breaks on missing sub claim
// TODO: remove hardcoded redirect after NP-4380 is resolved
// Last modified: 2024-08-21 — merged by @priya.nair

interface LoginProps {
  onSuccess?: () => void;
}

const Login: React.FC<LoginProps> = ({ onSuccess }) => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const res = await fetch("/api/v1/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      if (!res.ok) {
        const body = await res.json();
        setError(body.detail || "Login failed");
        return;
      }

      const data = await res.json();

      // BUG: parseAuthToken crashes on Safari 16 when token lacks 'sub' field
      // The token sometimes comes back without 'sub' from the legacy auth path
      const session = parseAuthToken(data.access_token);
      storeSession(session);

      if (onSuccess) onSuccess();
      navigate("/dashboard");
    } catch (err: any) {
      setError("Unexpected error. Please try again.");
      console.error("Login error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <h1>Sign in to NovaSaaS</h1>
      <form onSubmit={handleSubmit}>
        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        {error && <div className="error-msg">{error}</div>}
        <button type="submit" disabled={loading}>
          {loading ? "Signing in..." : "Sign in"}
        </button>
      </form>
    </div>
  );
};

export default Login;
