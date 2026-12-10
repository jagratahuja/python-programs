# Program G403 (Hello Sheets!!)

## Description

This Tkinter draft demonstrates sending two fields to a form connected to a spreadsheet.

## Tasks Included

- Task 1: Review the spreadsheet and form setup.
- Task 2: Collect a name and favourite place.
- Task 3: Send the two fields to a configured form from a callback.

## Concepts Practiced

- Tkinter
- Callback functions
- Query parameters
- HTTP requests

## Dependencies

- A graphical session and a Python installation with Tk support.
- Python packages `requests`.

## Known Limitations

- The script defines the widgets but has no Tkinter event loop. FORM_RESPONSE_URL, FORM_NAME_FIELD and FORM_PLACE_FIELD refer to a form you control. The callback submits the entered values when invoked in a running GUI.
- Use the full entry parameter names, such as entry.123456, for FORM_NAME_FIELD and FORM_PLACE_FIELD.
