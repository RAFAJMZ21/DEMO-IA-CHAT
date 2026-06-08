from sqlalchemy.orm import Session

from app.repositories.dashboard_repository import DashboardRepository


class DashboardService:
    def __init__(self, db: Session):
        self.repo = DashboardRepository(db)

    def get_resumen(self) -> dict:
        return self.repo.obtener_resumen_dashboard()

    def get_graficas(self) -> dict:
        return self.repo.obtener_graficas()
