# Tour Operator Booking Suite

**University of Sharjah · Software Engineering · Phase 3**

Tour Operator Booking Suite is an Odoo 19 Community addon for scheduling tours, reserving seats, and reviewing confirmed bookings. The `main` branch contains the integrated Nexus interface and Odoo backend. The team used Git branches to develop features in parallel and GitHub to review and integrate changes.

## Phase 3 use cases

| Use case | Odoo screen | What to try |
| --- | --- | --- |
| **Schedule Tour** | **Tour Setup**, then **Operations** | Create a tour package and add a driver, tour guide, and vehicle. Create a future departure with a time and capacity, then publish it. The app blocks overlapping departures within the same company. |
| **Create Booking** | **Create Booking** | Select or create a customer, choose a published departure, and enter the number of guests. Confirm the reservation and download its QR voucher. A confirmed booking reserves seats. Cancelling it releases them. |
| **View Booking Reports** | **Booking Reports** | Filter by departure date and review confirmed bookings and booking value. Use **All Bookings Summary PDF** to download the company-wide report. |

## Run the addon locally

1. Use Odoo 19 Community with PostgreSQL and wkhtmltopdf for PDF generation.
2. Clone this repository and add the absolute path to its `Workshop` folder to the Odoo `addons_path`. Keep your existing addon paths.
3. Restart Odoo. Open **Apps**, search for **Tour Operator Booking Suite**, and click **Activate**. If the addon is already installed, click **Upgrade**. If the addon is missing from the list, enable developer mode and select **Update Apps List**.
4. Assign the reviewer **Tour Operator / Manager** under **Settings → Users & Companies → Groups**. This role can demonstrate all three use cases. Open **Tour Operator** from the app menu.

## Database Overview

Odoo stores the tour module's records in PostgreSQL. A booking references a contact, tour package, and departure. Each departure references its package and the assigned driver, guide, and vehicle.

![PostgreSQL relationships between bookings, departures, contacts, tour packages, and operational resources](docs/images/postgresql-schema-overview.png)

The diagram shows the core tables and foreign keys verified in the Odoo 19 test database.

## Review the source and tests

- [Odoo addon and manifest](Workshop/tour_operator_booking/)
- [Booking, scheduling, and resource models](Workshop/tour_operator_booking/models/)
- [Nexus frontend components](Workshop/tour_operator_booking/static/src/components/)
- [Automated test suite](Workshop/tour_operator_booking/tests/)

The integrated release passed 27 automated Odoo tests. The Chromium walkthrough also verified tour publication, customer creation, OTA booking confirmation, voucher QR contents, summary PDF export, and seat recovery after cancellation.
