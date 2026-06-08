'use client';

import { Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

interface Props {
  labels: string[];
  values: number[];
  title: string;
}

export default function BarChart({ labels, values, title }: Props) {
  const data = {
    labels,
    datasets: [
      {
        label: title,
        data: values,
        backgroundColor: '#3b82f6',
      },
    ],
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-4 border">
      <h3 className="font-semibold mb-4">{title}</h3>
      <Bar data={data} options={{ responsive: true, plugins: { legend: { display: false } } }} />
    </div>
  );
}
