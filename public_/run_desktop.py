"""main.py — Runs Desktop GUI connected to Nakul, and Kashjot."""

from gui_storage import CreditRiskApp
from nakul_ml import predict_application
from core_oops import CreditRiskSystem, RiskAnalyzer, create_gui_predictor

if __name__ == "__main__":
    backend = CreditRiskSystem(RiskAnalyzer(predict_application))
    app = CreditRiskApp(predictor=create_gui_predictor(backend))
    app.mainloop()