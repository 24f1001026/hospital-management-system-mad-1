# Hospital Management System (HMS)

Hospital Management System (HMS)

Simple Flask app to manage departments, doctors and patients. 

- 3 level of users 
- 1 --> Admin is highest level who can manage everything and also create doctors in this app
- 2 --> Doctor is 2nd level user who can login by there username and passward , They are created by admin.
- 3 --> Patient is lowest level user who can register themselves and login .    

Quick start
- Run:
```powershell
python app.py
```
- Open: `http://127.0.0.1:8000/`   (default route 5000 but we fix it 8000 in our code )

Default admin (created automatically):
- Username: `Ayush30`

Notes
- If you see a `KeyError`, check the traceback to find which key is missing and confirm the form field `name` or `session` key exists.
- Make sure login completes before using pages that rely on `session['user_id']`.

Files

- `app.py` – main Flask app
- `models.py` – database models
- `templates/` –Required HTML templates 

That's it — simple and ready to run.

