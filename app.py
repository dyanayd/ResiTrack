import os
import csv
import random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, send_file

app = Flask(__name__)
CSV_FILE = 'resitrack_data.csv'


# Create the CSV file with headers if it doesn't exist
def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(
                ['Entry ID', 'Visitor Name','Phone Number', 'Purpose', 'Flat Address', 'Entry Time', 'Estimated Duration', 'Status'])


# Read and process the CSV to calculate real-time status
def get_processed_records():
    init_csv()
    records = []
    now = datetime.now()

    with open(CSV_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Status'] == 'OUT':
                row['Color'] = 'gray'
                row['Display Status'] = 'OUT'
            else:
                entry_time = datetime.strptime(row['Entry Time'], '%Y-%m-%d %H:%M:%S')
                est_duration = int(row['Estimated Duration'])
                elapsed_mins = (now - entry_time).total_seconds() / 60

                if elapsed_mins <= est_duration:
                    row['Color'] = 'green'
                    row['Display Status'] = 'IN'
                elif elapsed_mins <= est_duration + 15:
                    row['Color'] = '#d4ac0d'  # Dark Yellow/Gold for readability
                    row['Display Status'] = 'IN'
                else:
                    row['Color'] = 'red'
                    row['Display Status'] = 'OVERDUE'

            records.append(row)

    # Reverse so the newest entries show up at the top
    return list(reversed(records))


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add', methods=['GET', 'POST'])
def add_entry():
    if request.method == 'POST':
        init_csv()
        # Generate a random 6-digit ID
        entry_id = str(random.randint(100000, 999999))
        visitor_name = request.form['visitor_name']
        phone_number = request.form.get('phone_number')
        purpose = request.form['purpose']
        flat_address = request.form['flat_address']
        entry_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        estimated_duration = request.form['estimated_duration']
        status = 'IN'

        with open(CSV_FILE, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([entry_id, visitor_name, phone_number, purpose, flat_address, entry_time, estimated_duration, status])

        return redirect(url_for('view_entries'))

    return render_template('add_entry.html')


@app.route('/view')
def view_entries():
    records = get_processed_records()
    return render_template('view_entries.html', records=records, title="All Entries")


@app.route('/overtime')
def view_overtime():
    all_records = get_processed_records()
    # Filter only the red/overdue records
    overtime_records = [r for r in all_records if r['Display Status'] == 'OVERDUE']
    return render_template('view_entries.html', records=overtime_records, title="Overtime Visitors")


@app.route('/checkout/<entry_id>')
def checkout(entry_id):
    init_csv()
    rows = []
    # Read all rows and update the matching ID
    with open(CSV_FILE, 'r') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            if row['Entry ID'] == entry_id:
                row['Status'] = 'OUT'
            rows.append(row)

    # Write everything back
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return redirect(url_for('view_entries'))


@app.route('/export')
def export_csv():
    init_csv()
    return send_file(CSV_FILE, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)