# Classroom demo data

`python stockroom.py setup` prepares users, products and orders in a local database. For the purchasing and outbound demonstrations, use the project virtual environment to run `python backend/manage.py seed_week12` and then `python backend/manage.py seed_week13` after setup.

To try the CSV workflow, open **Import & export** as a warehouse manager or administrator, import [endterm-catalogue.csv](endterm-catalogue.csv) and search Products for `BIS-HUB7-GRY`. The file describes three fictional products and contains no customer information. Stock quantities are posted separately through Receiving.
