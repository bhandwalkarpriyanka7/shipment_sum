# Shipment Summary

This project runs a small Python program in your web browser. It reads `orders.csv` and shows shipped revenue by warehouse, pending orders, and cancelled orders. You can also download the generated `summary.txt` report.

## Open the page

Keep all five project files together in the same folder. For the browser page, publish the folder with GitHub Pages, or open it through a local web server. The page fetches the Python and CSV files by their filenames, so opening `index.html` directly as a `file://` page may block those requests.

## Change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the header row and these columns in the same order:

`order_id,warehouse,item,quantity,unit_price,status`

Add, edit, or remove order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv` in the project folder, then reload the page and run the summary again.
