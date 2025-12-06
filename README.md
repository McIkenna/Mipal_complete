# Mipal
This is the group-D application for the Mipal Analytic app


### Architecture Diagram
```mermaid
graph TD
    A[Source Data] --> B[Data Processing / Analytics / Predictions]
    B --> C[Dashboard Display and Interactions]
    A --> D[Database: PostgreSQL]
    D --> B
    B --> E[API]
    E --> F[Frontend: ReactJS]
    B --> G[Sales Analytics]
    B --> H[Predictions]
    B --> I[Buyers Trends]
```

### User Flow Diagram
```mermaid
graph TD
    A[User Login] --> B{Check Role}
    B -->|Admin| C[Admin Dashboard]
    B -->|Analyst| D[Analytics Dashboard]
    B -->|Manager| E[Manager Dashboard]
    C --> F[Filter KPIs]
    D --> F
    E --> F
    F --> G[Real-Time Visuals]
    F --> H[Run Predictions]
    H --> I[Forecast View]
```

### Database Structure Diagram
```mermaid
erDiagram
    USERS {
        int id PK
        string name
        string email
        string role
    }

    SALES_RECORD {
        int id PK
        date sale_date
        float amount
        int user_id FK
        int product_id FK
        int region_id FK
        int quantity_sold
    }

    INVENTORY {
        int id PK
        string product_name
        int quantity
        float price
    }

    REGION {
        int id PK
        string name
    }

    BUYER_REVIEW {
        int id PK
        int user_id FK
        int product_id FK
        int rating
        string review_text
        date review_date
    }

    CUSTOMER_SEARCH {
        int id PK
        int user_id FK
        string search_query
        int results_count
        date search_timestamp
    }

    USERS ||--o{ SALES_RECORD : has
    REGION ||--o{ SALES_RECORD : includes
    INVENTORY ||--o{ SALES_RECORD : records
    INVENTORY ||--o{ BUYER_REVIEW : receives
    USERS ||--o{ BUYER_REVIEW : writes
    USERS ||--o{ CUSTOMER_SEARCH : performs
```

### Class Diagram
```mermaid
classDiagram
    class User {
            +int id
            +string name
            +string email
            +string role
        }
    
        class SalesRecord {
            +int id
            +date sale_date
            +float amount
            +int user_id
            +int product_id
            +int region_id
            +int quantity_sold
        }
    
        class Inventory {
            +int id
            +string product_name
            +int quantity
            +float price
        }
    
        class Region {
            +int id
            +string name
        }
    
        class BuyerReview {
            +int id
            +int user_id
            +int product_id
            +int rating
            +string review_text
            +date review_date
        }
    
        class CustomerSearch {
            +int id
            +int user_id
            +string search_query
            +int results_count
            +date search_timestamp
        }
    
        %% Relationships
        User --> SalesRecord
        User --> BuyerReview
        User --> CustomerSearch
    
        Inventory --> SalesRecord
        Inventory --> BuyerReview
    
        Region --> SalesRecord
```
