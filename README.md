# testapps

A Django project containing multiple applications for learning, experimentation, and small utilities. Built while following the official [Django 6.1 tutorial](https://docs.djangoproject.com/en/6.1/intro/overview/) and expanded with additional apps over time.

## Apps

| App | Status | Description |
|-----|--------|-------------|
| `news` | In progress | Based on the [Django overview tutorial](https://docs.djangoproject.com/en/6.1/intro/overview/). A simple news/publishing app. |
| `pages` | In progress | Static/standalone pages app. |
| `tester` | In progess | Word-counting utility app. |
| *more* | — | Additional apps planned. |

## Requirements

- Python 3.x
- Django 6.1

## Getting Started

```bash
# Clone the repository
git clone <repo-url>
cd testapps

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install django

# Apply migrations
python manage.py migrate

# Run the development server
python manage.py runserver
```

## Screenshots news app - a newspaper archive
Retrieve articles written in 2020
![Articles made in 2020 ](news/screenshots/articles_for_2020.png)

## Screenshots pages app - SimpleTestCase 
Check that the about URL returns an HTTP 200 status code
![ test the about page url ](pages/screenshots/page_test.png)

## Screenshots pages app - post_list render  
Pages app renders data from the database
![ test the about page url ](pages/screenshots/post_list.png)

## Screenshots pages app - post_list render  
Use the hook setUpTestData() to create our test data
![ test the about page url ](pages/screenshots/test_case.png)

## Screenshots pages app - post_list render  
Use the hook setUpTestData() to create our test data
![ test the about page url ](pages/screenshots/unit_test.png)
