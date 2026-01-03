Automated Web Contact Extraction Pipeline (ETL)

A Python-based ETL (Extract, Transform, Load) pipeline designed to automate the discovery and extraction of contact information, specifically phone numbers and email addresses, from web resources.
Project Overview

This project implements an industry-standard approach to web scraping, focusing on data integrity and bot-detection bypass. It converts raw HTML content into structured, persistent data storage formats.
Technical Stack

    Extraction: Requests library for HTTP communication and custom User-Agent header management.

    Parsing: BeautifulSoup4 (BS4) for DOM tree navigation and text sanitization.

    Transformation: Regular Expressions (re) for pattern-based data identification and cleaning.

    Loading: CSV module for structured data serialization and persistence.

Engineering Features

    Identity Masking: Implementation of custom User-Agent headers to mimic browser behavior and prevent bot detection.

    Noise Filtering: Use of BeautifulSoup to strip HTML metadata and script tags, ensuring the Regex engine scans only human-readable text.

    Robust Pattern Matching: Flexible Regular Expressions utilizing optional quantifiers to handle varying whitespace formats such as tabs, newlines, and non-breaking spaces.

    Data Serialization: A Load phase using DictWriter to export unstructured findings into a structured CSV format suitable for downstream analysis.

Project Structure

├── main.py              # Core ETL logic
├── requirements.txt     # Dependency manifest
├── .gitignore           # File exclusion rules for Git
└── README.md            # Project documentation