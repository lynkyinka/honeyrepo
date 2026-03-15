import React, { useEffect, useState } from "react";
import { getSession } from "../utils/auth";

// TODO: wire up VendorAnalytics once SDK integration is done (NP-4502)
// TODO: remove mock data after API is stable

interface User {
  id: string;
  name: string;
  email: string;
  role: string;
}

const Dashboard: React.FC = () => {
  const [user, setUser] = useState<User | null>(null);

  useEffect(() => {
    const session = getSession();
    if (session) {
      setUser(session.user);
    }
  }, []);

  return (
    <div className="dashboard">
      <h2>Welcome, {user?.name ?? "User"}</h2>
      <p>Role: {user?.role}</p>
      {/* TODO: add analytics widget here */}
    </div>
  );
};

export default Dashboard;
