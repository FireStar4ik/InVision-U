"use client";

import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip } from 'recharts';

interface ChartProps {
  hybridScore: any;
  baselineScore: any;
}

export default function CandidateRadarChart({ hybridScore, baselineScore }: ChartProps) {
  const data = [
    {
      subject: 'Motivation',
      A: hybridScore?.motivation || 0,
      B: baselineScore?.motivation || 0,
      fullMark: 10,
    },
    {
      subject: 'Leadership',
      A: hybridScore?.leadership || 0,
      B: baselineScore?.leadership || 0,
      fullMark: 10,
    },
    {
      subject: 'Growth',
      A: hybridScore?.growth || 0,
      B: baselineScore?.growth || 0,
      fullMark: 10,
    },
    {
      subject: 'Initiative',
      A: hybridScore?.initiative || 0,
       // Initiative is not in baseline score for this demo, keeping it 0 to show gap
      B: 0,
      fullMark: 10,
    },
    {
      subject: 'Communication',
      A: hybridScore?.communication || 0,
      B: baselineScore?.communication || 0,
      fullMark: 10,
    },
    {
      subject: 'Authenticity',
      A: hybridScore?.authenticity || 0,
      B: 0, // Baseline lacks authenticity measure
      fullMark: 10,
    },
  ];

  return (
    <ResponsiveContainer width="100%" height="100%">
      <RadarChart cx="50%" cy="50%" outerRadius="70%" data={data}>
        <PolarGrid stroke="#3f3f46" />
        <PolarAngleAxis dataKey="subject" tick={{ fill: '#a1a1aa', fontSize: 12 }} />
        <PolarRadiusAxis angle={30} domain={[0, 10]} max={10} tick={{ fill: '#52525b', fontSize: 10 }} />
        <Radar
          name="Hybrid Engine Score"
          dataKey="A"
          stroke="#3b82f6"
          fill="#3b82f6"
          fillOpacity={0.5}
        />
        <Radar
          name="Rule-based Baseline"
          dataKey="B"
          stroke="#52525b"
          fill="#52525b"
          fillOpacity={0.3}
        />
        <Tooltip
          contentStyle={{ backgroundColor: '#18181b', border: '1px solid #27272a', borderRadius: '8px' }}
          itemStyle={{ color: '#e4e4e7' }}
        />
      </RadarChart>
    </ResponsiveContainer>
  );
}
