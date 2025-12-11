# SPM Technical Task – Django REST API (Companies & Clients Management)

This project implements a simple Django REST Framework system that manages **Companies**, **Clients**, and an **Approval Workflow**.  
The goal is to store structured data and ensure that every added object goes through an approval process.

---

## 🚀 Features

### ✔ Company Management
- Add Companies  
- Retrieve Companies  
- Each company belongs to a type:  
  - `small_business`  
  - `startup`  
  - `corporate`  
- Each type can have different related data (employees, revenue, investors, etc.)

### ✔ Client Management
- Add Clients  
- Retrieve Clients  
- Each client is linked to a company

### ✔ Approval System
Every time a Company or Client is created:
- An `Approval` object is automatically created  
- Default status = `"pending"`  
- Admin can change status to `"approved"` or `"rejected"`  
- API returns data in this format:

```json
{
  "data": { ... },
  "approval": { ... }
}
