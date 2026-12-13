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
- HTTP POST form fields
- HTTP requests

## Dependencies

- A graphical session and a Python installation with Tk support.
- Python packages `requests`.

## Known Limitations

- The script defines the widgets but has no Tkinter event loop. FORM_RESPONSE_URL, FORM_NAME_FIELD and FORM_PLACE_FIELD refer to a form you control. Use a trusted HTTPS form you control and fictitious inputs. The callback now sends fields in the POST body without following redirects. Check the sheet separately to confirm receipt.
- Use the full entry parameter names, such as entry.123456, for FORM_NAME_FIELD and FORM_PLACE_FIELD.
