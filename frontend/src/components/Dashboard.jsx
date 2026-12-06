import React, { useEffect, useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://localhost:8080";

export default function Dashboard({ activeView }) {
  const [matches, setMatches] = useState([]);

  useEffect(() => {
    async function load() {
      try {
        const res = await fetch(`${API}/api/events`);
        if (res.ok) {
          setMatches(await res.json());
        }
      } catch {
        setMatches([]);
      }
    }
    load();
  }, [activeView]);

  return (
    <section className="space-y-4">
      <h1 className="text-2xl font-semibold">Recommended Campus & Tech Events</h1>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {matches.map((ev) => (
          <article key={ev.code} className="rounded-xl border bg-white p-4 shadow-sm">
            <span className="text-xs font-medium uppercase text-rose-700">{ev.category}</span>
            <h2 className="mt-1 text-lg font-bold">{ev.name}</h2>
            <p className="text-sm text-slate-600">
              Date: {ev.date} • Seats left: {ev.seatsLeft}
            </p>
          </article>
        ))}
      </div>
    </section>
  );
}
