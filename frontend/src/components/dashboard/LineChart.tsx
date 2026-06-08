'use client';

import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend);

interface Props {
  labels: string[];
  values: number[];
  title: string;
}

export default function LineChart({ labels, values, title }: Props) {
  const data = {
    labels,
    datasets: [
      {
        label: title,
        data: values,
        borderColor: '#16a34a',
        backgroundColor: 'rgba(22, 163, 74, 0.1)',
        tension: 0.3,
      },
    ],
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-4 border">
      <h3 className="font-semibold mb-4">{title}</h3>
      <Line data={data} options={{ responsive: true }} />
    </div>
  );
}
