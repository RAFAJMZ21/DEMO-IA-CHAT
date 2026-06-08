'use client';

import { Pie } from 'react-chartjs-2';
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js';

ChartJS.register(ArcElement, Tooltip, Legend);

interface Props {
  labels: string[];
  values: number[];
  title: string;
}

export default function PieChart({ labels, values, title }: Props) {
  const colors = ['#3b82f6', '#16a34a', '#f59e0b', '#ef4444', '#8b5cf6'];
  const data = {
    labels,
    datasets: [
      {
        data: values,
        backgroundColor: colors.slice(0, labels.length),
      },
    ],
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-4 border">
      <h3 className="font-semibold mb-4">{title}</h3>
      <Pie data={data} options={{ responsive: true }} />
    </div>
  );
}
