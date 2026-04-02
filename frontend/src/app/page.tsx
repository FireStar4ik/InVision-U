"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { BadgeAlert, Search, Filter } from "lucide-react";

export default function Home() {
  const [candidates, setCandidates] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/candidates/")
      .then((res) => res.json())
      .then((data) => {
        setCandidates(data.candidates || []);
        setLoading(false);
      })
      .catch((err) => {
        console.error(err);
        setLoading(false);
      });
  }, []);

  return (
    <div className="p-8 max-w-6xl mx-auto">
      <header className="mb-8">
        <h2 className="text-3xl font-bold tracking-tight">Cohort 2026 Screening</h2>
        <p className="text-neutral-400 mt-2">
          Review candidates processed by the LeaderLens hybrid scoring engine.
        </p>
      </header>

      <div className="flex gap-4 mb-6">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-neutral-500" />
          <input 
            type="text" 
            placeholder="Search candidates..." 
            className="w-full bg-neutral-900 border border-neutral-800 rounded-lg pl-10 pr-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/50"
          />
        </div>
        <button className="flex items-center gap-2 px-4 py-2 bg-neutral-900 border border-neutral-800 rounded-lg text-sm hover:bg-neutral-800 transition-colors">
          <Filter className="w-4 h-4" />
          More Filters
        </button>
      </div>

      <div className="rounded-xl border border-neutral-800 overflow-hidden bg-neutral-900/30">
        <div className="overflow-x-auto">
          <table className="w-full text-sm text-left">
            <thead className="bg-neutral-900 border-b border-neutral-800 text-neutral-400">
              <tr>
                <th className="px-6 py-4 font-medium">Candidate</th>
                <th className="px-6 py-4 font-medium">Region</th>
                <th className="px-6 py-4 font-medium">Review Status</th>
                <th className="px-6 py-4 font-medium">Baseline (Rule-based)</th>
                <th className="px-6 py-4 font-medium">LeaderLens Score</th>
                <th className="px-6 py-4 font-medium">Gap Analysis</th>
                <th className="px-6 py-4 text-right font-medium">Action</th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan={7} className="px-6 py-8 text-center text-neutral-500">
                    Loading candidates...
                  </td>
                </tr>
              ) : (
                candidates.map((c: any) => {
                  const baseline = c.baseline_score?.total || 0;
                  const hybrid = c.hybrid_score?.total || 0;
                  const diff = hybrid - baseline;
                  
                  return (
                    <tr key={c.id} className="border-b border-neutral-800/50 hover:bg-neutral-800/30 transition-colors">
                      <td className="px-6 py-4 font-medium">
                        <div className="flex items-center gap-2">
                          {c.name}
                          {c.flags?.length > 0 && (
                            <BadgeAlert className="w-4 h-4 text-amber-500" title="Has warning flags" />
                          )}
                        </div>
                      </td>
                      <td className="px-6 py-4 text-neutral-400">{c.region}</td>
                      <td className="px-6 py-4">
                        <span className={`px-2 py-1 rounded text-xs font-medium ${
                          c.shortlist_recommendation === 'Shortlist' ? 'bg-emerald-500/10 text-emerald-400' :
                          c.shortlist_recommendation === 'Manual Review' ? 'bg-amber-500/10 text-amber-400' :
                          'bg-neutral-800 text-neutral-400'
                        }`}>
                          {c.shortlist_recommendation}
                        </span>
                      </td>
                      <td className="px-6 py-4 tabular-nums text-neutral-400">
                        {baseline.toFixed(1)} / 10
                      </td>
                      <td className="px-6 py-4 tabular-nums font-semibold text-blue-400">
                        {hybrid.toFixed(1)} / 10
                      </td>
                      <td className="px-6 py-4">
                        <span className={`flex items-center text-xs font-medium ${
                          diff > 0 ? 'text-emerald-400' : diff < 0 ? 'text-red-400' : 'text-neutral-400'
                        }`}>
                          {diff > 0 ? '+' : ''}{diff.toFixed(1)} 
                          {diff > 1 && <span className="ml-2 text-neutral-500 font-normal">(High Potential Hidden)</span>}
                          {diff < -2 && <span className="ml-2 text-neutral-500 font-normal">(Shallow Polish)</span>}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-right">
                        <Link 
                          href={`/candidate/${c.id}`} 
                          className="inline-flex items-center justify-center rounded-lg bg-white/10 px-3 py-1.5 text-sm font-medium hover:bg-white/20 transition-colors"
                        >
                          View Profile
                        </Link>
                      </td>
                    </tr>
                  )
                })
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
