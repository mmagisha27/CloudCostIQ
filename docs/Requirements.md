# CloudCostIQ - Requirements

## Problem Statement

Students and startups often struggle to estimate cloud deployment costs and choose cost-effective cloud architectures before deployment.

## Objective

Develop a platform that:

- Estimates cloud costs
- Optimizes cloud spending
- Recommends cheaper alternatives
- Generates budget-friendly architectures

---

## User Types

### Student

Needs low-cost deployment recommendations.

### Startup

Needs cost planning and architecture recommendations.

### Cloud Beginner

Needs cloud pricing awareness.

---

## Functional Requirements

### Module 1 - Cost Calculator

Inputs:

- EC2 Type
- Number of Instances
- Storage
- Database

Outputs:

- Monthly Cost
- Yearly Cost

### Module 2 - Optimization Engine

Inputs:

- Existing Architecture

Outputs:

- Optimization Suggestions
- Potential Savings

### Module 3 - Student Budget Mode

Inputs:

- Budget
- Project Type

Outputs:

- Recommended Architecture
- Estimated Cost

---

## Non Functional Requirements

### Performance

Response Time < 2 Seconds

### Security

Input Validation

### Availability

Available 24/7 when deployed