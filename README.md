# Paws & Bubbles Pet Grooming Manager

## Business Problem
Paws & Bubbles is a small pet grooming business that needs a simple way to organize customer and pet information. The shop also needs help keep track of completed grooming services. This app helps the owner manage customers, pets, appointments, and grooming revenue.

## Business Question
Which grooming services generate the most revenue, and how many appointments should the business expect each week?


## How to Run

1. Clone the repository:
   git clone [BMIS365-Final-Project](https://github.com/meganmccluskey/BMIS365-Final-Project)

2. Open the project folder:
   cd YOUR-REPOSITORY-NAME

3. Install the required library:
   pip install matplotlib

4. Run the application:
   python main.py

5. Choose an option from the menu. Select option 8 to save your information and exit.

## Menu Options
1. View customers and pets
2. Add or update a customer
3. Schedule an appointment
4. View appointments
5. Record a completed service
6. Sales report
7. View charts
8. Save and exit
9. Run appointment simulation

## Charts

![Revenue by Grooming Service](revenue_by_service.png)

Full Groom generates the most revenue, followed by Bath and Brush and Nail Trim.

![Appointments by Day](appointments_by_day.png)

This chart shows how many grooming appointments were completed each day, helping the business owner understand daily appointment activity.

## Files
- `main.py` - Displays the menu and runs the program.
- `grooming.py` - Manages customer information and completed grooming transactions.
- `reports.py` - Creates the sales report and charts.
- `customers.csv` - Stores customer and pet information.
- `appointments.csv` - Stores completed grooming service transactions.
- `revenue_by_service.png` - Bar chart showing revenue by grooming service.
- `appointments_by_day.png` - Line chart showing appointments by day.
- `README.md` - Provides project information and instructions.
- simulation.py - Runs the weekly appointment demand simulation.
- simulation_results.png - Displays the simulation results.
- scheduled_appointments.csv - Stores scheduled appointments. 

## Simulation

**Question:** How many appointments should Paws and Bubbles offer weekly to accommodate customers?

**How it works:** The simulation uses random numbers to represent the number of appointment requests received each day.

The business operates five days per week. Each day, the simulation generates between 1 and 7 appointment requests.

I simulated 1,000 weeks for four different appointment capacities: 10, 15, 20, and 25 weekly appointment slots.

The simulation measures the average number of appointment requests that cannot be accommodated.

![Simulation Results](simulation_results.png) 

**Recommendation:** The program suggests how many appointment slots the business should offer each week to keep the number of missed appointment requests below one on average. This helps the business decide how many customers it can accommodate each week.

**Assumtion:** The simulation assumes that every business day receives between 1 and 7 appointment requests.
In real life, customer demand may vary on the day of the week, season, and type of grooming service.

## Author
Megan McCluskey