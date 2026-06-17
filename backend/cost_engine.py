def calculate_cost(ec2_count, storage_gb, database_type):

    ec2_cost = ec2_count * 300
    storage_cost = storage_gb * 2

    db_costs = {
        "postgresql": 300,
        "mysql": 250,
        "mongodb": 350,
        "none": 0
    }

    database_cost = db_costs.get(database_type.lower(), 0)

    total_cost = ec2_cost + storage_cost + database_cost

    return {
        "ec2_cost": ec2_cost,
        "storage_cost": storage_cost,
        "database_cost": database_cost,
        "total_cost": total_cost
    }


def optimize_cost(ec2_count, storage_gb, database_type):

    current = calculate_cost(
        ec2_count,
        storage_gb,
        database_type
    )

    optimized_ec2 = max(1, ec2_count // 2)
    optimized_storage = int(storage_gb * 0.7)

    optimized = calculate_cost(
        optimized_ec2,
        optimized_storage,
        database_type
    )

    savings = current["total_cost"] - optimized["total_cost"]

    return {
        "current_cost": current["total_cost"],
        "optimized_cost": optimized["total_cost"],
        "savings": savings,
        "recommendation": [
            f"Reduce EC2 instances from {ec2_count} to {optimized_ec2}",
            f"Reduce storage from {storage_gb}GB to {optimized_storage}GB"
        ]
    }

def budget_planner(budget):

    if budget <= 500:
        architecture = {
            "ec2": 1,
            "storage": 20,
            "database": "none",
            "estimated_cost": 340
        }

    elif budget <= 1000:
        architecture = {
            "ec2": 2,
            "storage": 50,
            "database": "mysql",
            "estimated_cost": 950
        }

    else:
        architecture = {
            "ec2": 3,
            "storage": 100,
            "database": "postgresql",
            "estimated_cost": 1400
        }

    return architecture

def startup_architecture(startup_type, expected_users, budget):

    architectures = {

        "ecommerce": {
            "architecture": "2 EC2 + PostgreSQL + S3",
            "estimated_cost": 3200
        },

        "saas": {
            "architecture": "3 EC2 + PostgreSQL + Load Balancer",
            "estimated_cost": 4500
        },

        "ai": {
            "architecture": "GPU EC2 + S3 + PostgreSQL",
            "estimated_cost": 6000
        },

        "portfolio": {
            "architecture": "1 EC2 + S3",
            "estimated_cost": 800
        }
    }

    result = architectures.get(
        startup_type.lower(),
        {
            "architecture": "1 EC2",
            "estimated_cost": 1000
        }
    )

    return {
        "startup_type": startup_type,
        "expected_users": expected_users,
        "recommended_architecture": result["architecture"],
        "estimated_cost": result["estimated_cost"],
        "remaining_budget": budget - result["estimated_cost"]
    }

def startup_architecture(
    startup_type,
    expected_users,
    budget
):

    architecture = []

    if expected_users < 1000:

        architecture = [
            "1 EC2 Instance",
            "20GB Storage",
            "No Load Balancer"
        ]

        cost = 1000

    elif expected_users < 10000:

        architecture = [
            "2 EC2 Instances",
            "PostgreSQL Database",
            "100GB Storage",
            "Load Balancer"
        ]

        cost = 3000

    else:

        architecture = [
            "4 EC2 Instances",
            "PostgreSQL Database",
            "500GB Storage",
            "Load Balancer",
            "CloudFront CDN"
        ]

        cost = 6000

    return {
        "startup_type": startup_type,
        "expected_users": expected_users,
        "recommended_architecture": architecture,
        "estimated_cost": cost
    }

def architecture_diagram(
    startup_type,
    expected_users
):

    if expected_users < 1000:

        diagram = [
            "Internet",
            "EC2 Instance",
            "Storage"
        ]

    elif expected_users < 10000:

        diagram = [
            "Internet",
            "Load Balancer",
            "2 EC2 Instances",
            "PostgreSQL Database",
            "S3 Storage"
        ]

    else:

        diagram = [
            "Internet",
            "Load Balancer",
            "Auto Scaling Group",
            "4 EC2 Instances",
            "PostgreSQL Database",
            "CloudFront CDN",
            "S3 Storage"
        ]

    return {
        "startup_type": startup_type,
        "architecture": diagram
    }


def smart_service_recommendation(
    startup_type,
    users,
    budget
):

    if startup_type.lower() == "food delivery":

        return {
            "load_balancer":
                "Application Load Balancer",

            "compute":
                "2 x t3.micro",

            "database":
                "Amazon RDS PostgreSQL",

            "storage":
                "Amazon S3 Standard",

            "cdn":
                "CloudFront",

            "reasons": [
                "ALB handles web traffic efficiently",
                "t3.micro reduces startup cost",
                "RDS provides managed backups",
                "S3 stores images and files",
                "CloudFront improves performance"
            ]
        }

    elif startup_type.lower() == "ecommerce":

        return {
            "load_balancer":
                "Application Load Balancer",

            "compute":
                "2 x t3.small",

            "database":
                "Amazon RDS MySQL",

            "storage":
                "Amazon S3 Standard",

            "cdn":
                "CloudFront",

            "reasons": [
                "MySQL is common for ecommerce",
                "S3 stores product images",
                "CloudFront improves page speed"
            ]
        }

    else:

        return {
            "load_balancer":
                "Application Load Balancer",

            "compute":
                "t3.micro",

            "database":
                "Amazon RDS PostgreSQL",

            "storage":
                "Amazon S3 Standard",

            "cdn":
                "CloudFront",

            "reasons": [
                "General purpose architecture"
            ]
        }


# ==========================
# VERSION 7
# RISK ANALYZER
# ==========================

def risk_analyzer(startup_type, users, budget):

    risks = []
    risk_level = "Low"

    if users > 10000:
        risks.append("Traffic spike risk")

    if budget < 5000:
        risks.append("Insufficient infrastructure budget")

    if users > 50000:
        risks.append("Need auto scaling")

    if len(risks) >= 3:
        risk_level = "High"

    elif len(risks) >= 1:
        risk_level = "Medium"

    return {
        "risk_level": risk_level,
        "risks": risks,
        "recommendations": [
            "Enable Auto Scaling",
            "Enable CloudFront",
            "Enable Backup Strategy"
        ]
    }


# ==========================
# VERSION 8
# SCALABILITY PREDICTOR
# ==========================

def scalability_predictor(current_users, future_users):

    growth = future_users / current_users

    return {
        "growth_factor": round(growth, 2),
        "recommended_ec2": int(growth * 2),
        "recommended_storage": int(growth * 100),
        "recommended_database": "Amazon RDS PostgreSQL"
    }


# ==========================
# VERSION 9
# MULTI CLOUD COMPARISON
# ==========================

def multi_cloud_comparison(ec2, storage):

    aws_cost = (ec2 * 300) + (storage * 2)
    azure_cost = (ec2 * 320) + (storage * 2.2)
    gcp_cost = (ec2 * 280) + (storage * 2)

    best = "AWS"

    if azure_cost < aws_cost and azure_cost < gcp_cost:
        best = "Azure"

    elif gcp_cost < aws_cost and gcp_cost < azure_cost:
        best = "Google Cloud"

    return {
        "aws": aws_cost,
        "azure": azure_cost,
        "gcp": gcp_cost,
        "best_choice": best
    }


# ==========================
# VERSION 10
# SECURITY ADVISOR
# ==========================

def security_advisor(users):

    score = 100
    missing = []

    if users > 1000:
        score -= 10
        missing.append("Web Application Firewall")

    if users > 5000:
        score -= 10
        missing.append("Multi Factor Authentication")

    if users > 10000:
        score -= 10
        missing.append("Encryption at Rest")

    return {
        "security_score": score,
        "missing_controls": missing,
        "recommendations": [
            "Enable AWS WAF",
            "Enable KMS Encryption",
            "Enable MFA",
            "Enable IAM Roles"
        ]
    }


# ==========================
# VERSION 11
# DISASTER RECOVERY PLANNER
# ==========================

def disaster_recovery_planner(users, critical_app):

    if critical_app:

        return {
            "backup_strategy":
                "Cross Region Replication",

            "rto":
                "15 Minutes",

            "rpo":
                "5 Minutes",

            "monthly_dr_cost":
                2500,

            "recommendations": [
                "Enable Multi-AZ",
                "Enable S3 Cross Region Replication",
                "Enable Automated Backups",
                "Enable Disaster Recovery Testing"
            ]
        }

    return {
        "backup_strategy":
            "Daily Backup",

        "rto":
            "4 Hours",

        "rpo":
            "1 Hour",

        "monthly_dr_cost":
            500,

        "recommendations": [
            "Enable Daily Snapshot"
        ]
    }

# =====================================
# VERSION 11
# DISASTER RECOVERY PLANNER
# =====================================

def disaster_recovery_planner(users, critical_app):

    if critical_app:

        return {
            "backup_strategy":
                "Cross Region Replication",

            "rto":
                "15 Minutes",

            "rpo":
                "5 Minutes",

            "monthly_cost":
                2500,

            "recommendations": [
                "Enable Multi AZ",
                "Enable Automated Backups",
                "Enable Cross Region Replication"
            ]
        }

    return {
        "backup_strategy":
            "Daily Backup",

        "rto":
            "4 Hours",

        "rpo":
            "1 Hour",

        "monthly_cost":
            500,

        "recommendations": [
                "Enable Daily Snapshot"
            ]
    }


# =====================================
# VERSION 12
# COST FORECASTING
# =====================================

def cost_forecast(current_cost,
                  growth_rate,
                  months):

    forecast = []

    cost = current_cost

    for month in range(1, months + 1):

        forecast.append({
            "month": month,
            "cost": round(cost, 2)
        })

        cost = cost + (
            cost * growth_rate / 100
        )

    return {
        "forecast": forecast
    }


# =====================================
# VERSION 13
# AUTO SCALING ADVISOR
# =====================================

def auto_scaling_advisor(users):

    if users < 1000:

        return {
            "auto_scaling":
                "Not Required",

            "recommended_instances":
                1
        }

    elif users < 10000:

        return {
            "auto_scaling":
                "Recommended",

            "recommended_instances":
                2
        }

    else:

        return {
            "auto_scaling":
                "Strongly Recommended",

            "recommended_instances":
                4
        }


# =====================================
# VERSION 14
# CARBON FOOTPRINT
# =====================================

def carbon_footprint(ec2_count,
                     storage_gb):

    carbon_score = (
        ec2_count * 15
    ) + (
        storage_gb * 0.2
    )

    return {

        "estimated_carbon_score":
            round(carbon_score, 2),

        "recommendations": [

            "Use Auto Scaling",

            "Delete Unused Resources",

            "Use S3 Lifecycle Policies",

            "Use Graviton Instances"
        ]
    }