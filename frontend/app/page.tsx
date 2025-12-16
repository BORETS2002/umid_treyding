'use client';
import { useEffect, useState } from 'react';
import { SignalCard } from '../components/SignalCard';

interface Signal {
  symbol: string;
  action: string;
  price: number;
  tp: number;
  sl: number;
  confidence: number;
  is_halal: boolean;
}

export default function Home() {
  const [signals, setSignals] = useState<Signal[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // 100% Free Deployment: Backend URL from Render
    const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

    fetch(`${API_URL}/api/signals`)
      .then((res) => res.json())
      .then((data) => {
        setSignals(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Failed to fetch signals:", err);
        setLoading(false);
      });
  }, []);

  return (
    <main className="min-h-screen bg-gray-900 text-white p-8 font-sans">
      <header className="mb-8 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-green-400 to-blue-500">
            Halal Trading Agent
          </h1>
          <p className="text-gray-400">AI-Powered 24/7 Market Analysis</p>
        </div>
        <div className="bg-gray-800 px-4 py-2 rounded-full border border-gray-700">
          <span className="text-green-500 font-bold">● System Active</span>
        </div>
      </header>

      {loading ? (
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-green-500"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {signals.map((signal) => (
            <SignalCard key={signal.symbol} signal={signal} />
          ))}
        </div>
      )}
    </main>
  );
}
