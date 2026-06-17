from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from cost_engine import (
    calculate_cost,
    optimize_cost,
    budget_planner,
    startup_architecture,
    architecture_diagram,
    smart_service_recommendation,
    risk_analyzer,
    scalability_predictor,
    multi_cloud_comparison,
    security_advisor,
    disaster_recovery_planner,
    cost_forecast,
    auto_scaling_advisor,
    carbon_footprint

)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class CostRequest(BaseModel):
    ec2_count: int
    storage_gb: int
    database_type: str


class OptimizationRequest(BaseModel):
    ec2_count: int
    storage_gb: int
    database_type: str


class BudgetRequest(BaseModel):
    budget: int


class StartupRequest(BaseModel):
    startup_type: str
    expected_users: int
    budget: int


class DiagramRequest(BaseModel):
    startup_type: str
    expected_users: int

class ServiceRequest(BaseModel):
    startup_type: str
    users: int
    budget: int

class RiskRequest(BaseModel):
    startup_type: str
    users: int
    budget: int


class ScaleRequest(BaseModel):
    current_users: int
    future_users: int


class CloudComparisonRequest(BaseModel):
    ec2: int
    storage: int


class SecurityRequest(BaseModel):
    users: int

class DisasterRecoveryRequest(BaseModel):
    users: int
    critical_app: bool

class DisasterRecoveryRequest(BaseModel):
    users: int
    critical_app: bool


class ForecastRequest(BaseModel):
    current_cost: float
    growth_rate: float
    months: int


class AutoScalingRequest(BaseModel):
    users: int


class CarbonRequest(BaseModel):
    ec2_count: int
    storage_gb: int


@app.get("/")
def home():
    return {"message": "CloudCostIQ API Running"}


@app.post("/calculate-cost")
def calculate(request: CostRequest):

    return calculate_cost(
        request.ec2_count,
        request.storage_gb,
        request.database_type
    )


@app.post("/optimize-cost")
def optimize(request: OptimizationRequest):

    return optimize_cost(
        request.ec2_count,
        request.storage_gb,
        request.database_type
    )


@app.post("/budget-planner")
def plan_budget(request: BudgetRequest):

    return budget_planner(
        request.budget
    )


@app.post("/startup-architecture")
def startup_plan(request: StartupRequest):

    return startup_architecture(
        request.startup_type,
        request.expected_users,
        request.budget
    )


@app.post("/architecture-diagram")
def generate_diagram(request: DiagramRequest):

    return architecture_diagram(
        request.startup_type,
        request.expected_users
    )

@app.post("/service-recommendation")
def recommend_service(
    request: ServiceRequest
):

    return smart_service_recommendation(
        request.startup_type,
        request.users,
        request.budget
    )


# VERSION 7

@app.post("/risk-analyzer")
def analyze_risk(request: RiskRequest):

    return risk_analyzer(
        request.startup_type,
        request.users,
        request.budget
    )


# VERSION 8

@app.post("/scalability-predictor")
def scale_predict(request: ScaleRequest):

    return scalability_predictor(
        request.current_users,
        request.future_users
    )


# VERSION 9

@app.post("/multi-cloud-comparison")
def compare_clouds(
    request: CloudComparisonRequest
):

    return multi_cloud_comparison(
        request.ec2,
        request.storage
    )


# VERSION 10

@app.post("/security-advisor")
def security_check(
    request: SecurityRequest
):

    return security_advisor(
        request.users
    )

@app.post("/disaster-recovery")
def disaster_recovery(
    request: DisasterRecoveryRequest
):

    return disaster_recovery_planner(
        request.users,
        request.critical_app
    )

# =====================================
# VERSION 11
# DISASTER RECOVERY
# =====================================

@app.post("/disaster-recovery")
def disaster_recovery(
    request: DisasterRecoveryRequest
):

    return disaster_recovery_planner(
        request.users,
        request.critical_app
    )


# =====================================
# VERSION 12
# COST FORECAST
# =====================================

@app.post("/cost-forecast")
def forecast(
    request: ForecastRequest
):

    return cost_forecast(
        request.current_cost,
        request.growth_rate,
        request.months
    )


# =====================================
# VERSION 13
# AUTO SCALING
# =====================================

@app.post("/auto-scaling")
def auto_scaling(
    request: AutoScalingRequest
):

    return auto_scaling_advisor(
        request.users
    )


# =====================================
# VERSION 14
# CARBON FOOTPRINT
# =====================================

@app.post("/carbon-footprint")
def carbon(
    request: CarbonRequest
):

    return carbon_footprint(
        request.ec2_count,
        request.storage_gb
    )
