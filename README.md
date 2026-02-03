# 🏠 House Price Prediction API

An end-to-end **Machine Learning model deployment project** built using **FastAPI** and **Docker**.  
This project exposes a trained ML model as a REST API for real-time house price prediction.

---

## Overview

This project demonstrates how to:
- Train a machine learning model using Python
- Serve the model using a FastAPI REST API
- Containerize the application using Docker
- Make the service **cloud-ready** for deployment on platforms like AWS, Azure, or GCP

>  Note:  
> The application is containerized and designed for cloud deployment.  
> Deployment steps are production-aligned and tested locally using Docker.

---

##  Features

- Machine Learning model trained using **scikit-learn**
- REST API built with **FastAPI**
- Interactive API testing using **Swagger UI**
- Dockerized for consistent and portable deployment
- Cloud-ready architecture (AWS / Azure / GCP compatible)

---

## Tech Stack

- Python  
- FastAPI  
- Scikit-learn  
- Docker  
- Uvicorn  

---

##  Project Structure

```text
house-price-api/
│
├── app/
│   ├── main.py            # FastAPI application
│   └── __init__.py
│
├── model/
│   ├── model.pkl          # Trained ML model
│   └── train.py           # Model training script
│
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
└── README.md              # Project documentation

