# CS 340 – Client/Server Development
**DeQuanda G. Defoe | Southern New Hampshire University**

## Project overview
The Grazioso Salvare dashboard uses the Austin Animal Center Outcomes dataset to help staff identify potential rescue dog candidates. It uses MongoDB, Python, Dash, an interactive table, a breed distribution chart, and a map of the selected animal's recorded location.

## How do you write programs that are maintainable, readable, and adaptable?
I organize code into reusable components, use descriptive names, and document important functionality. In Project One, I developed the AnimalShelter Python module and reused its database read functionality in Project Two. Separating the database connection and queries from the dashboard made it easier to troubleshoot and update the interface without rewriting the database logic. In the future, I could adapt the module for inventory management or appointment scheduling by changing the database and collection settings and adding any necessary operations.

## How do you approach a problem as a computer scientist?
I start by reviewing client requirements and breaking the problem into smaller tasks. For Grazioso Salvare, I translated rescue requirements into MongoDB filters based on breed, sex, animal type, and age. I connected the filters to the table and charts using callbacks and tested each rescue category and the reset option. My testing returned 17 water rescue records, five mountain or wilderness rescue records, and four disaster or individual tracking records. Reset restored 10,001 records. Unlike assignments focused on a single programming task, this project required me to integrate a database, reusable Python code, and a user-facing dashboard. For future clients, I would use requirements analysis, schema planning, modular development, query validation, and incremental testing.

## What do computer scientists do, and why does it matter?
Computer scientists apply programming, data management, and problem-solving to real-world challenges. This dashboard helps Grazioso Salvare narrow a large dataset to potential candidates without manually reviewing every record. The table, breed chart, and map support more informed decisions. Because the data contains historical shelter outcomes, matching a filter does not guarantee an animal is currently available or suitable for training.

## Running the portfolio code
Keep the notebook, Python module, and logo in the same directory. Use the course MongoDB environment with the `aac.animals` collection and `aacuser` account. Set the `AAC_PASSWORD` environment variable in the environment running Jupyter before launching the notebook. The portfolio notebook uses this variable instead of a hard-coded password. See the Project Two Word README for additional setup instructions and original testing evidence.

## AI usage acknowledgment
I used OpenAI's ChatGPT to help organize and refine this reflection and prepare the portfolio files. The reflection is based on my CS 340 project work and documented results.
