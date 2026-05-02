# MarketPro

MarketPro is a Django-based Farmer Marketing system with multiple role-based apps and a single login flow.

## Features
- Single login page with phone/password authentication
- Role selection for Farmer, Consumer, Fitiside Company, Tools Company, Transporter, Storage Provider
- Role-specific registration forms and dashboards
- Farmers can upload crop products, tools, transport offers, and storage availability
- Service providers can upload their offerings and services
- Dynamic market, fitiside, tools, transport, and storage listings in the database
- Notification system for uploads and activity

## Setup
1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```
4. Run the server:
   ```bash
   python manage.py runserver
   ```

## Notes
- The custom user model uses phone number as the login field.
- Admin is available at `/admin/`.
