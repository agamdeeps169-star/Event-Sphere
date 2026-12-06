import React, { useEffect, useState } from "react";
import Dashboard from "./components/Dashboard";

export default function App() {
  const [view, setView] = useState("dashboard");
  return (
    <div className="min-h-screen bg-slate-50">
      <header className="border-b bg-white px-6 py-4 flex items-center justify-between">
        <span className="text-xl font-bold text-rose-800">Event Sphere</span>
        <nav className="flex gap-4 text-sm font-medium">
          <button onClick={() => setView("dashboard")} className="hover:text-rose-700">
            Dashboard
          </button>
          <button onClick={() => setView("directory")} className="hover:text-rose-700">
            Events
          </button>
          <button onClick={() => setView("profile")} className="hover:text-rose-700">
            Profile
          </button>
        </nav>
      </header>
      <main className="max-w-6xl mx-auto p-6">
        <Dashboard activeView={view} />
      </main>
    </div>
  );
}
