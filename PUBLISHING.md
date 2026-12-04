# Publish this project with GitHub Pages

1. Sign in to GitHub and create a **new public repository**. Give it a project name, such as `shipment-summary`.
2. Upload these five files to the **top level** of the repository (the main file list). Do not put them inside another folder:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
3. Open the repository's **Settings** tab.
4. In the left menu, open **Pages**.
5. Under the build and deployment settings, choose **Deploy from a branch**.
6. Select branch **main** and folder **/(root)**.
7. Click **Save**.
8. Wait for GitHub Pages to publish the site. The Pages screen will show the website link. Open that link to use the shipment summary page.

## Troubleshooting

### A file is missing

Check that `index.html`, `shipment_summary.py`, and `orders.csv` are all at the top level of the repository, beside one another. Check spelling and capitalization. GitHub Pages file names are case-sensitive. If you changed a file name, change the matching name in `index.html` too.

### My changes do not appear yet

Make sure your changes were committed to the `main` branch. Wait a few minutes for GitHub Pages to rebuild, then refresh the page. If the browser still shows an older version, try a hard refresh or open the page in a private window.
