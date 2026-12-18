# Assignment 6 - Web Service Client Integration and Testing

**Project title:** Kissan Direct: A Farm-to-Business Marketplace for Direct Farmer-to-Buyer Crop Selling Without Middlemen

Student Name: ____________________  
Roll Number: ____________________  
Course/Semester: MCA  
Institute: ____________________  
Faculty: ____________________  
Submission date: ____________________  

## Assignment Report

## 1. Aim

To integrate a user-facing client with the Kissan Direct web service and test the main farmer-to-business transaction flow.

## 2. Problem statement

A web service is useful only when a client can use it correctly. This assignment provides browser and command-line clients, request collection assets, and an integration smoke test for the REST API.

## 3. Objectives

Build a simple browser interface to create and search listings; submit buyer orders; use a CLI client; define repeatable API requests in Postman; verify stock and order totals through an automated smoke test.

## 4. Tools and technologies

HTML, CSS, JavaScript Fetch API, Python standard library, FastAPI backend from Assignment 4 and Postman collection JSON.

## 5. Architecture

User interacts with browser or CLI client. The client makes HTTP requests to the REST API. The API validates requests, reads/writes SQLite, and returns JSON. The smoke test verifies end-to-end expected outcomes.

## 6. Client features

The browser page displays crop listings, searches by crop or location, publishes a new crop, and submits an order. The Python CLI can list crops or create a sample crop. The Postman collection contains health, list, create, order and list-orders requests.

## 7. Integration test flow

Start Assignment 4. Run python smoke_test.py. The test checks the health endpoint, creates a crop, places an order, confirms the order total, confirms that available stock is reduced, and verifies that an oversize order is rejected.

## 8. Test cases

TC-01 health response is HTTP 200; TC-02 valid listing returns HTTP 201; TC-03 listing is visible; TC-04 valid order returns HTTP 201 with correct total; TC-05 stock decreases; TC-06 excess quantity returns HTTP 400.

## 9. Expected outcome

The client can call the API and display responses. A successful smoke test prints a PASS message. Postman requests allow the same API contract to be tested manually.

## 10. Limitations and conclusion

This prototype does not include login, payments or shipment tracking. Browser/API cross-origin settings may need adjustment when served from a different origin. The assignment demonstrates client-server communication and repeatable integration tests for the Kissan Direct marketplace.

## Run Instructions

See the README.md in this folder for the exact commands and endpoints.

Academic note: Replace placeholders and verify against the official assignment sheet before submission.