import os
import requests
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Fetch an image from the given URL and save it in the Fetched_Images directory.
    Demonstrates Ubuntu principles: Community, Respect, Sharing, and Practicality.
    """
    # Create directory for fetched images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Respect: Send request to the web community
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Check for valid image content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ Skipping: {url} does not point to an image (Content-Type: {content_type})")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename, generate one using hash
        if not filename:
            filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"

        # Full save path
        save_path = os.path.join(save_dir, filename)

        # Prevent duplicates
        if os.path.exists(save_path):
            print(f"ℹ️ Skipping duplicate: {filename}")
            return

        # Save image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved as {save_path}")

    except requests.exceptions.RequestException as e:
        # Respect: handle network errors gracefully
        print(f"❌ Error fetching {url}: {e}")


if __name__ == "__main__":
    print("🌍 Ubuntu-Inspired Image Fetcher")
    print('"I am because we are" - Connecting with the web community\n')

    # Allow multiple URLs
    urls = input("Enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\n✨ Done! Your images are organized in the 'Fetched_Images' directory.")
