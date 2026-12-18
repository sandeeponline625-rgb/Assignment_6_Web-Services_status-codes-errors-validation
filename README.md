# Assignment 6 - Client Integration and Testing

**Project:** Kissan Direct: A Farm-to-Business Marketplace for Direct Farmer-to-Buyer Crop Selling Without Middlemen

## Objective
Connect a browser-based marketplace client and command-line client to the REST service, and verify the main user journey using an automated smoke test and a Postman collection.

## Start the backend
First follow `Assignment_4_REST_API/README.md` and run the API on `http://127.0.0.1:8000`.

## Use the browser client
Open `index.html` in a browser. It supports adding a crop listing, searching crops by name/location, and placing an order. If the browser blocks local-file API requests due to CORS, serve the folder instead with `python3 -m http.server 8080` and open `http://127.0.0.1:8080`; the included REST API enables CORS for this coursework demo.

## CLI client
```bash
python cli_client.py
```

## Automated integration smoke test
With Assignment 4 running in another terminal, execute:
```bash
python smoke_test.py
```
Expected output begins with `PASS` when creation, ordering, stock updates and oversell prevention all work. The script creates test data in the local database.

## Postman
Import `postman_collection.json` into Postman and send requests in order. Update `crop_id` in the order request to the id returned by Create crop.

## Test cases
| ID | Test | Expected result |
|---|---|---|
| TC-01 | Check API home | HTTP 200 |
| TC-02 | Create valid crop listing | HTTP 201 and listing id |
| TC-03 | List crops | Listing visible in JSON and browser |
| TC-04 | Place valid order | HTTP 201 and correct total |
| TC-05 | Check remaining stock | Stock reduced by ordered amount |
| TC-06 | Order more than available | HTTP 400, order rejected |

## Limitation
This is a coursework prototype, not a production marketplace. It does not implement authentication, payment settlement, logistics, or production-grade concurrency controls.
