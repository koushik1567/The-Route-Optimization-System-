# Run Website

Use this file to start the whole website:

[run_website.bat](run_website.bat)

Double-click `run_website.bat`. It starts the Flask server and opens the website automatically.

Keep the command window open while using the website.

Website link:

[http://localhost:5000/](http://localhost:5000/)

If the browser is already open on this link and shows an error, run `run_website.bat` first and then refresh the browser page.

If you want to run it manually, start the web app from this folder:

`E:\Tharun\Projects\INT428\delivery-route-optimizer\delivery-route-optimizer`

Run:

```bash
cd E:\Tharun\Projects\INT428\delivery-route-optimizer\delivery-route-optimizer
pip install -r requirements.txt
py app.py
```

If `py` does not work on your machine, try:

```bash
python app.py
```

When the terminal shows Flask is serving the app, open:

- [http://localhost:5000/](http://localhost:5000/)
- [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

If the page does not open, make sure:

- `py app.py` is still running
- you started it inside the nested `delivery-route-optimizer` folder
- Flask finished starting without errors
