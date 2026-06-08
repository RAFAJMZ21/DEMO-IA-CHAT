export interface User {
  id: number;
  nombre: string;
  email: string;
  rol: string;
  activo: boolean;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user?: User;
}

export interface DashboardResumen {
  ventas_totales: number;
  ventas_mes: number;
  ticket_promedio: number;
  num_sucursales: number;
  productos_mas_vendidos: { producto: string; cantidad: number; total: number }[];
}

export interface ChatMessage {
  id: number;
  sesion_id: string;
  rol_mensaje: string;
  contenido: string;
  intencion?: string;
  created_at: string;
}

export interface Reporte {
  id: number;
  tipo: string;
  fecha_inicio: string;
  fecha_fin: string;
  estado: string;
  task_id?: string;
}
