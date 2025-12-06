# Use the official PostgreSQL image
FROM python:3.9

# Update the package lists
RUN apt-get update

COPY . /src
# Set the working directory (optional, PostgreSQL doesn't require this)
WORKDIR /src

# Install the python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the Python Application
CMD ["python", "postgres.py"]