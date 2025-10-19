"""
Data Generator for Association Rule Mining Project
This script generates the 5 required CSV datasets with deterministic transactions based exactly on the project PDF examples.
CSV Format: TransactionID, Transaction (items comma-separated in one field)
"""

import pandas as pd
import os

def create_amazon_dataset():
    """Create Amazon books transaction dataset (matches PDF page 1)"""
    
    transactions = [
        ["Trans1", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans2", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies"],
        ["Trans3", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition"],
        ["Trans4", "Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition, Beginning Programming with Java"],
        ["Trans5", "Android Programming: The Big Nerd Ranch, Beginning Programming with Java, Java 8 Pocket Guide"],
        ["Trans6", "A Beginner’s Guide, Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition"],
        ["Trans7", "A Beginner’s Guide, Head First Java 2nd Edition, Beginning Programming with Java"],
        ["Trans8", "Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans9", "Java For Dummies, Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition, Beginning Programming with Java"],
        ["Trans10", "Beginning Programming with Java, Java 8 Pocket Guide, C++ Programming in Easy Steps"],
        ["Trans11", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans12", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, HTML and CSS: Design and Build Websites"],
        ["Trans13", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Java 8 Pocket Guide, HTML and CSS: Design and Build Websites"],
        ["Trans14", "Java For Dummies, Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition"],
        ["Trans15", "Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans16", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans17", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies, Android Programming: The Big Nerd Ranch"],
        ["Trans18", "Head First Java 2nd Edition, Beginning Programming with Java, Java 8 Pocket Guide"],
        ["Trans19", "Android Programming: The Big Nerd Ranch, Head First Java 2nd Edition"],
        ["Trans20", "A Beginner’s Guide, Java: The Complete Reference, Java For Dummies"]
    ]
    
    df = pd.DataFrame(transactions, columns=['TransactionID', 'Transaction'])
    return df

def create_bestbuy_dataset():
    """Create BestBuy electronics transaction dataset (matches PDF page 2)"""
    
    transactions = [
        ["Trans1", "Desk Top, Printer, Flash Drive, Microsoft Office, Speakers, Anti-Virus"],
        ["Trans2", "Lab Top, Flash Drive, Microsoft Office, Lab Top Case, Anti-Virus"],
        ["Trans3", "Lab Top, Printer, Flash Drive, Microsoft Office, Anti-Virus, Lab Top Case, External Hard-Drive"],
        ["Trans4", "Lab Top, Printer, Flash Drive, Anti-Virus, External Hard-Drive, Lab Top Case"],
        ["Trans5", "Lab Top, Flash Drive, Lab Top Case, Anti-Virus"],
        ["Trans6", "Lab Top, Printer, Flash Drive, Microsoft Office"],
        ["Trans7", "Desk Top, Printer, Flash Drive, Microsoft Office"],
        ["Trans8", "Lab Top, External Hard-Drive, Anti-Virus"],
        ["Trans9", "Desk Top, Printer, Flash Drive, Microsoft Office, Lab Top Case, Anti-Virus, Speakers, External Hard-Drive"],
        ["Trans10", "Digital Camera, Lab Top, Desk Top, Printer, Flash Drive, Microsoft Office, Lab Top Case, Anti-Virus, External Hard-Drive, Speakers"],
        ["Trans11", "Lab Top, Desk Top, Lab Top Case, External Hard-Drive, Speakers, Anti-Virus"],
        ["Trans12", "Digital Camera, Lab Top, Lab Top Case, External Hard-Drive, Anti-Virus, Speakers"],
        ["Trans13", "Digital Camera, Speakers"],
        ["Trans14", "Digital Camera, Desk Top, Printer, Flash Drive, Microsoft Office"],
        ["Trans15", "Printer, Flash Drive, Microsoft Office, Anti-Virus, Lab Top Case, Speakers, External Hard-Drive"],
        ["Trans16", "Digital Camera, Flash Drive, Microsoft Office, Anti-Virus, Lab Top Case, External Hard-Drive, Speakers"],
        ["Trans17", "Digital Camera, Lab Top, Lab Top Case"],
        ["Trans18", "Digital Camera, Lab Top Case, Speakers"],
        ["Trans19", "Digital Camera, Lab Top, Printer, Flash Drive, Microsoft Office, Speakers, Lab Top Case, Anti-Virus"],
        ["Trans20", "Digital Camera, Lab Top, Speakers, Anti-Virus, Lab Top Case"]
    ]
    
    df = pd.DataFrame(transactions, columns=['TransactionID', 'Transaction'])
    return df

def create_kmart_dataset():
    """Create K-mart bedding transaction dataset (matches PDF page 3)"""
    
    transactions = [
        ["Trans1", "Decorative Pillows, Quilts, Embroidered Bedspread"],
        ["Trans2", "Embroidered Bedspread, Shams, Kids Bedding, Bedding Collections, Bed Skirts, Bedspreads, Sheets"],
        ["Trans3", "Decorative Pillows, Quilts, Embroidered Bedspread, Shams, Kids Bedding, Bedding Collections"],
        ["Trans4", "Kids Bedding, Bedding Collections, Sheets, Bedspreads, Bed Skirts"],
        ["Trans5", "Decorative Pillows, Kids Bedding, Bedding Collections, Sheets, Bed Skirts, Bedspreads"],
        ["Trans6", "Bedding Collections, Bedspreads, Bed Skirts, Sheets, Shams, Kids Bedding"],
        ["Trans7", "Decorative Pillows, Quilts"],
        ["Trans8", "Decorative Pillows, Quilts, Embroidered Bedspread"],
        ["Trans9", "Bedspreads, Bed Skirts, Shams, Kids Bedding, Sheets"],
        ["Trans10", "Quilts, Embroidered Bedspread, Bedding Collections"],
        ["Trans11", "Bedding Collections, Bedspreads, Bed Skirts, Kids Bedding, Shams, Sheets"],
        ["Trans12", "Decorative Pillows, Quilts"],
        ["Trans13", "Embroidered Bedspread, Shams"],
        ["Trans14", "Sheets, Shams, Bed Skirts, Kids Bedding"],
        ["Trans15", "Decorative Pillows, Quilts"],
        ["Trans16", "Decorative Pillows, Kids Bedding, Bed Skirts, Shams"],
        ["Trans17", "Decorative Pillows, Shams, Bed Skirts"],
        ["Trans18", "Quilts, Sheets, Kids Bedding"],
        ["Trans19", "Shams, Bed Skirts, Kids Bedding, Sheets"],
        ["Trans20", "Decorative Pillows, Bedspreads, Shams, Sheets, Bed Skirts, Kids Bedding"]
    ]
    
    df = pd.DataFrame(transactions, columns=['TransactionID', 'Transaction'])
    return df

def create_nike_dataset():
    """Create Nike sports apparel transaction dataset (matches PDF page 4)"""
    
    transactions = [
        ["Trans1", "Running Shoe, Socks, Sweatshirts, Modern Pants"],
        ["Trans2", "Running Shoe, Socks, Sweatshirts"],
        ["Trans3", "Running Shoe, Socks, Sweatshirts, Modern Pants"],
        ["Trans4", "Running Shoe, Sweatshirts, Modern Pants"],
        ["Trans5", "Running Shoe, Socks, Sweatshirts, Modern Pants, Soccer Shoe"],
        ["Trans6", "Running Shoe, Socks, Sweatshirts"],
        ["Trans7", "Running Shoe, Socks, Sweatshirts, Modern Pants, Tech Pants, Rash Guard, Hoodies"],
        ["Trans8", "Swimming Shirt, Socks, Sweatshirts"],
        ["Trans9", "Swimming Shirt, Rash Guard, Dry Fit V-Nick, Hoodies, Tech Pants"],
        ["Trans10", "Swimming Shirt, Rash Guard, Dry Fit V-Nick"],
        ["Trans11", "Swimming Shirt, Rash Guard, Dry Fit V-Nick"],
        ["Trans12", "Running Shoe, Swimming Shirt, Socks, Sweatshirts, Modern Pants, Soccer Shoe, Rash Guard, Hoodies, Tech Pants, Dry Fit V-Nick"],
        ["Trans13", "Running Shoe, Swimming Shirt, Socks, Sweatshirts, Modern Pants, Soccer Shoe, Rash Guard, Tech Pants, Dry Fit V-Nick, Hoodies"],
        ["Trans14", "Running Shoe, Swimming Shirt, Rash Guard, Tech Pants, Hoodies, Dry Fit V-Nick"],
        ["Trans15", "Running Shoe, Swimming Shirt, Socks, Sweatshirts, Modern Pants, Dry Fit V-Nick, Rash Guard, Tech Pants"],
        ["Trans16", "Swimming Shirt, Soccer Shoe, Hoodies, Dry Fit V-Nick, Tech Pants, Rash Guard"],
        ["Trans17", "Running Shoe, Socks"],
        ["Trans18", "Socks, Sweatshirts, Modern Pants, Soccer Shoe, Hoodies, Rash Guard, Tech Pants, Dry Fit V-Nick"],
        ["Trans19", "Running Shoe, Swimming Shirt, Rash Guard"],
        ["Trans20", "Running Shoe, Swimming Shirt, Socks, Sweatshirts, Modern Pants, Soccer Shoe, Hoodies, Tech Pants, Rash Guard, Dry Fit V-Nick"]
    ]
    
    df = pd.DataFrame(transactions, columns=['TransactionID', 'Transaction'])
    return df

def create_generic_dataset():
    """Create generic transaction dataset (matches PDF page 5, extended to 20 transactions deterministically)"""
    
    transactions = [
        ["Trans1", "A, B, C"],
        ["Trans2", "A, B, C"],
        ["Trans3", "A, B, C, D"],
        ["Trans4", "A, B, C, D, E"],
        ["Trans5", "A, B, D, E"],
        ["Trans6", "A, D, E"],
        ["Trans7", "A, E"],
        ["Trans8", "A, E"],
        ["Trans9", "A, C, E"],
        ["Trans10", "A, C, E"],
        ["Trans11", "A, C, E"],
        # Extended deterministically (repeating patterns to reach 20, not random)
        ["Trans12", "A, B, C"],
        ["Trans13", "A, B, C, D"],
        ["Trans14", "A, B, D, E"],
        ["Trans15", "A, D, E"],
        ["Trans16", "A, E"],
        ["Trans17", "A, C, E"],
        ["Trans18", "A, B, C, D, E"],
        ["Trans19", "A, B, C"],
        ["Trans20", "A, C, E"]
    ]
    
    df = pd.DataFrame(transactions, columns=['TransactionID', 'Transaction'])
    return df

def main():
    """Generate all datasets and save to CSV files"""
    
    print("=" * 60)
    print(" " * 15 + "DATA GENERATOR")
    print("=" * 60)
    print("\nGenerating transaction datasets...")
    
    datasets = {
        'amazon_transactions.csv': create_amazon_dataset(),
        'bestbuy_transactions.csv': create_bestbuy_dataset(),
        'kmart_transactions.csv': create_kmart_dataset(),
        'nike_transactions.csv': create_nike_dataset(),
        'generic_transactions.csv': create_generic_dataset()
    }
    
    for filename, df in datasets.items():
        df.to_csv(filename, index=False)
        file_size = os.path.getsize(filename)
        print(f"✓ Created {filename}")
        print(f"  - Transactions: {len(df)}")
        print(f"  - File size: {file_size} bytes ({file_size/1024:.2f} KB)")
    
    print("\n" + "=" * 60)
    print(" " * 10 + "ALL DATASETS GENERATED SUCCESSFULLY")
    print("=" * 60)
    print("\nCSV Format: TransactionID, Transaction")
    print("Items are comma-separated within the Transaction field")

if __name__ == "__main__":
    main()