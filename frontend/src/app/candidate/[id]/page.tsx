"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import RadarChart from "@/components/RadarChart";
import { ArrowLeft, CheckCircle, AlertTriangle, AlertCircle, Quote } from "lucide-react";

export default function CandidateProfile() {
  const { id } = useParams();
  const router = useRouter();
  const [candidate, setCandidate] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [evaluating, setEvaluating] = useState(false);

  useEffect(() => {
    fetch(`http://127.0.0.1:8000/api/candidates/${id}`)
      .then((res) => {
        if (!res.ok) throw new Error("Not found");
        return res.json();
      })
      .then((data) => {
        setCandidate(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error(err);
        setLoading(false);
      });
  }, [id]);

  const handleEvaluate = async () => {
    setEvaluating(true);
    try {
      const res = await fetch(`http://127.0.0.1:8000/api/candidates/${id}/evaluate`, {
        method: "POST"
      });
      if (!res.ok) {
        const errorData = await res.json();
        alert(`API Error: ${errorData.detail}`);
      } else {
        const updatedData = await res.json();
        setCandidate(updatedData);
      }
    } catch (error) {
      console.error(error);
      alert("Failed to evaluate candidate.");
    } finally {
      setEvaluating(false);
    }
  };

  if (loading) return <div className="p-12 text-center text-neutral-500">Loading candidate profile...</div>;
  if (!candidate) return <div className="p-12 text-center text-red-500">Candidate not found</div>;

  return (
    <div className="p-8 max-w-7xl mx-auto flex flex-col h-full overflow-y-auto">
      <Link href="/" className="inline-flex items-center text-sm text-neutral-400 hover:text-white mb-6 w-fit transition-colors">
        <ArrowLeft className="w-4 h-4 mr-2" />
        Back to Cohort Array
      </Link>

      <div className="flex items-start justify-between mb-8">
        <div>
          <h2 className="text-3xl font-bold">{candidate.name}</h2>
          <div className="text-neutral-400 mt-1 flex items-center gap-3 text-sm">
            <span>{candidate.region}</span>
            <span className="w-1 h-1 bg-neutral-700 rounded-full"></span>
            <span>ID: {candidate.id}</span>
          </div>
        </div>

        <div className="flex gap-3 items-center">
          <button 
            onClick={handleEvaluate}
            disabled={evaluating}
            className={`px-4 py-2 rounded-lg border border-purple-500/30 font-medium text-sm transition-colors ${
              evaluating ? 'bg-purple-900/20 text-purple-400/50 cursor-wait' : 'bg-purple-600 hover:bg-purple-500 text-white shadow-lg shadow-purple-500/20'
            }`}
          >
            {evaluating ? "⏳ AI Analyzing..." : "✨ Scan with OpenAI"}
          </button>
          
          <div className={`px-4 py-2 rounded-lg border flex flex-col items-center justify-center ${
            candidate.shortlist_recommendation === 'Shortlist' ? 'bg-emerald-500/10 border-emerald-500/30' : 
            'bg-amber-500/10 border-amber-500/30'
          }`}>
            <span className="text-xs uppercase tracking-wider text-neutral-400">Recommendation</span>
            <span className="font-medium text-lg text-white">{candidate.shortlist_recommendation}</span>
          </div>
          <div className="px-5 py-2 rounded-lg bg-neutral-900 border border-neutral-800 text-center">
            <span className="text-xs uppercase tracking-wider text-neutral-400">Hybrid Score</span>
            <div className="font-bold text-2xl text-blue-400">{candidate.hybrid_score?.total.toFixed(1)}</div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-1">
        
        {/* Left Column: Data & Flags */}
        <div className="lg:col-span-1 space-y-6 flex flex-col">
          {candidate.flags?.length > 0 && (
            <div className="p-4 rounded-xl border border-red-900/50 bg-red-950/20">
              <h3 className="text-red-400 font-medium flex items-center gap-2 mb-3">
                <AlertTriangle className="w-5 h-5" /> Risk Flags Identified
              </h3>
              <ul className="space-y-3">
                {candidate.flags.map((flag: any, idx: number) => (
                  <li key={idx} className="text-sm bg-red-900/20 p-3 rounded-lg border border-red-900/30">
                    <span className="block font-medium text-red-300 capitalize">{flag.type.replace('_', ' ')}</span>
                    <span className="text-red-200/70 mt-1 block">{flag.description}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="p-5 rounded-xl border border-neutral-800 bg-neutral-900 overflow-hidden flex-1 flex flex-col">
             <h3 className="font-medium mb-4">Score Analysis</h3>
             <div className="flex-1 min-h-[300px] w-full">
               <RadarChart hybridScore={candidate.hybrid_score} baselineScore={candidate.baseline_score} />
             </div>
             <div className="mt-4 flex flex-col gap-2 text-xs text-neutral-400 border-t border-neutral-800 pt-3">
                <div className="flex justify-between items-center bg-neutral-950 p-2 rounded">
                  <div className="flex items-center gap-2"><div className="w-3 h-3 bg-blue-500 rounded-sm"></div> Hybrid Engine</div>
                  <span className="font-medium text-white">{candidate.hybrid_score?.total.toFixed(1)}/10</span>
                </div>
                <div className="flex justify-between items-center bg-neutral-950 p-2 rounded">
                   <div className="flex items-center gap-2"><div className="w-3 h-3 bg-neutral-500 rounded-sm opacity-50"></div> Baseline AI</div>
                   <span className="font-medium text-white">{candidate.baseline_score?.total.toFixed(1)}/10</span>
                </div>
             </div>
          </div>
        </div>

        {/* Right Column: Evidence & Review */}
        <div className="lg:col-span-2 flex flex-col gap-6">
          <div className="p-6 rounded-xl border border-neutral-800 bg-neutral-900 flex-1">
             <h3 className="font-medium text-lg mb-4 flex items-center gap-2">
               Evidence Explorer
               <span className="text-xs font-normal text-neutral-400 ml-2">Extracted signals from raw data</span>
             </h3>
             
             {candidate.evidence?.length > 0 ? (
               <div className="space-y-4">
                 {candidate.evidence.map((ev: any, idx: number) => (
                   <div key={idx} className="p-4 rounded-lg bg-neutral-950 border border-neutral-800 relative">
                     <span className="absolute top-4 right-4 text-xs font-medium bg-neutral-800 text-neutral-300 px-2 py-1 rounded">
                       {ev.dimension} Signal
                     </span>
                     <Quote className="w-4 h-4 text-neutral-600 mb-2" />
                     <p className="text-sm italic text-neutral-300 mb-4">&quot;{ev.excerpt}&quot;</p>
                     
                     <div className="text-sm bg-blue-900/10 text-blue-300/80 p-3 rounded-md border-l-4 border-blue-500/50">
                        <span className="block font-medium text-blue-400 mb-1">AI Reasoning</span>
                        {ev.reasoning}
                     </div>
                   </div>
                 ))}
               </div>
             ) : (
                <div className="text-center p-8 text-neutral-500 border border-dashed border-neutral-800 rounded-lg">
                  No explicit primary evidence signals extracted. 
                  Profile might be too generic.
                </div>
             )}

             {/* Application form preview */}
             <div className="mt-8 border-t border-neutral-800 pt-6">
                <h4 className="text-sm font-medium mb-3 text-neutral-400">Raw Data (abridged)</h4>
                <div className="grid grid-cols-2 gap-4 mb-4">
                  <div className="bg-neutral-950 p-3 rounded border border-neutral-800">
                    <div className="text-xs text-neutral-500 uppercase">Achievements Count</div>
                    <div className="font-medium mt-1">{candidate.raw_data.achievements_count}</div>
                  </div>
                  <div className="bg-neutral-950 p-3 rounded border border-neutral-800">
                    <div className="text-xs text-neutral-500 uppercase">Extracurriculars</div>
                    <div className="font-medium mt-1">{candidate.raw_data.extracurricular_count}</div>
                  </div>
                </div>
             </div>
          </div>

          <div className="p-5 rounded-xl border border-neutral-700 bg-neutral-800/50">
            <h3 className="font-medium mb-3 flex items-center gap-2">
              <CheckCircle className="w-4 h-4 text-blue-400"/>
              Admissions Committee Decision
            </h3>
            <p className="text-sm text-neutral-400 mb-4">
              AI recommendations are highly suggestive but the final evaluation for inVision U is human-made.
            </p>
            <div className="flex gap-3">
              <button 
                onClick={() => { alert('In Demo MVP, this routes API request to hold') }}
                className="flex-1 py-2 rounded-lg border border-neutral-600 hover:bg-neutral-700 transition font-medium text-sm"
              >
                Send to Review
              </button>
              <button 
                onClick={() => { alert('Decision Saved: Shortlisted') }}
                className="flex-[2] py-2 rounded-lg bg-blue-600 hover:bg-blue-500 transition font-medium text-sm text-white"
              >
                Confirm Recommendation ({candidate.shortlist_recommendation})
              </button>
            </div>
          </div>

        </div>

      </div>
    </div>
  );
}
