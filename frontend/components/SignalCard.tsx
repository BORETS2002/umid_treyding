import React from 'react';

interface Signal {
    symbol: string;
    action: string;
    price: number;
    tp: number;
    sl: number;
    confidence: number;
    is_halal: boolean;
}

interface SignalCardProps {
    signal: Signal;
}

export const SignalCard: React.FC<SignalCardProps> = ({ signal }) => {
    return (
        <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 hover:border-green-500 transition-all shadow-lg shadow-green-900/10">
            <div className="flex justify-between items-start mb-4">
                <h2 className="text-2xl font-bold">{signal.symbol}</h2>
                <span className={`px-3 py-1 rounded-full text-sm font-bold ${signal.action === 'BUY' ? 'bg-green-500/20 text-green-400' :
                        signal.action === 'SELL' ? 'bg-red-500/20 text-red-400' : 'bg-gray-500/20 text-gray-400'
                    }`}>
                    {signal.action}
                </span>
            </div>

            <div className="space-y-2 mb-4">
                <div className="flex justify-between">
                    <span className="text-gray-400">Price</span>
                    <span className="font-mono text-xl">${signal.price.toLocaleString()}</span>
                </div>
                <div className="flex justify-between">
                    <span className="text-gray-400">Confidence</span>
                    <div className="flex items-center">
                        <div className="w-24 h-2 bg-gray-700 rounded-full mr-2">
                            <div className="h-full bg-blue-500 rounded-full" style={{ width: `${signal.confidence * 100}%` }}></div>
                        </div>
                        <span>{(signal.confidence * 100).toFixed(0)}%</span>
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-2 gap-4 pt-4 border-t border-gray-700">
                <div>
                    <label className="text-xs text-gray-500 uppercase">Target (TP)</label>
                    <p className="text-green-400 font-mono font-bold">${signal.tp.toLocaleString()}</p>
                </div>
                <div>
                    <label className="text-xs text-gray-500 uppercase">Stop Loss (SL)</label>
                    <p className="text-red-400 font-mono font-bold">${signal.sl.toLocaleString()}</p>
                </div>
            </div>

            {signal.is_halal && (
                <div className="mt-4 flex items-center justify-center text-xs text-emerald-300 bg-emerald-900/30 py-1 rounded">
                    ✓ Halal Compliance Verified
                </div>
            )}
        </div>
    );
};
