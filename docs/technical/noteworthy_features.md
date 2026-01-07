< [Table of Contents](./technical.md)

# Noteworthy Technical Features

## Margin Detection Algorithm
This application disects PDF documents. Part of that process is detecting and removing the margins of a page to necessarily ignore irrelavent information. The disection is done use computer vision (python cv2). In particular, images of a sample of pages are taken and overlayed on top of eachother until a general shape of the body of the document is visible. Through a series of image filters this shape is refined. Then the edges of shape are detected and a width/height + offsets are defined for both landscape and portrait pages independently. A bleed is also applied providing minimal and standardized margin. A confidence threshold is checked to ensure accuracy and avoid cutting off parts of the body. 

## PDF Table detection + Conversion to HTML
This application uses a ML modles `microsoft/table-transformer-detection` and `microsoft/table-structure-recognition-v1.1-all` for PDF table detection and structure defining. From there a custom algorithm is used to turn the definition into HTML. The algorithm creates a virtual m×n grid where m is the maximum number of vertical cell boundries, and n is maximum number of horizontal cell boundires. The cells are mapped onto the grid using their width/height + position. Finally, the text is from each cell is extracted using `pymupdf`, and if unsuccessfuly using computer vision (cv2) and tesseract OCR. The grid with each cell's contents is then simply converted to HTML with defined colspan/rowspan. 

## Shunting Yard Algorithm
**This has been replaced with python's `eval` method. See:**
- e31d73d3440136077edc3e01e3127d3c3d50a427 (migrating from Java to Python)
- 47861ac03922a48bf8151b4bcb3bb98df4e0d226 (Replacing with `eval` method)

This application can derive further insights from variables found in the PDF. This is done by computing mathematical equations given the found variables. The equations are written as strings with each variable starting with the `$` character (PHP notation). Variables may consist of numbers, letters (case-sensitive), and underscores. Python math library functions are available such as `pow`, `sin`, `log`, etc. These mathematical expressions are written in the user interface, saved to the database, and computed during the `Expression Evaluation` step. An example equation may be: `$x * log($y_2)`. 

## Unit Conversions
In order to achieve data normalization a conversion algorithm has been implemeted for all extracted numeric parameters. The user is expected to provide a desired unit of measurement from the given parameter. The system will attempt to convert all LLM extractions to this unit of measurement. Conversions are defined in a database table using a `from unit` a `to unit` and an `expression`. To convert from one unit to another the system loads all relevant conversion (of the given unit's dimension) into memory. Then it tries to find a path from the LLM's extracted unit of measurement to the desired unit of measurement. Once the path is found the system chains all expressions results together where one's output becomes the input into the next one until the chain is complete and the desired unit of measurement is achieved. If no path can be found an error message is added to the task object.

## System Distribution and Worker Modularity
This system is flexible in its modularity. Using a master-worker architecture the system can have one worker or many. These workers can be defined on a single host or on many hosts. The workers connect to the message borker (RabbitMQ) using the AMQP protocol. From the user interface (UI) the user can select the worker that each batch of tasks will be sent to. The workers provide information on connection/availability and which steps they are capable of performing (some require hardware acceleration) to the UI. See Celery Log Streaming below to learn how currently executing tasks send information to the frontend.

## Celery Log Streaming
Logs from celery can be streamed back to the angular frontend via RabbitMQ and a websocket. The Logs are volatile, meaning once read they become inaccessible. However, they are persistent in the sense that each must be read exactly once and until they are read they will linger with the message broker. A special token sent via this logs is used to tell the frontend to query the backend for the latest data. 

## Vector + Lucene Searching
This application uses both vector searching and lucene to find the most relavent text for a particular question. The same text-chuncks are used for both searchs, and lucene saves index files to the springboot app's disk for lucene searches. Vectors are created in python and saved to the MariaDB database as a vector object. Vector searches are performed directly in MariaDB using a cosine similary. The available vector sizes are `768`, `1024`, `4096`. Bigger is not necessarily better with embeddings.

## Agentic Prompting
This application uses a agentic flow for prompting LLMs. Instead of single-shot RAG prompting, the system gives the LLM a question and two tools (vector and lucene searching) to find the answer. The LLM has a fixed number of allowed attempts before the application gives up on the question. The LLM may choose to use multiple tools in a single message, including multiple usages of a single tool. Thus, the attempt-limit may not be overly prohibitive. 

## Database Data Integrity
The database uses a series of stored procedures, triggers, and constraint definitions to maintain data integrity. For example, soft deletes are hanled via triggers and hard deletes via constraints. The stored procs are used strategically in the codebase to ensure stale data is discarded before new data is inserted (atomically). 

## Custom Python ORM
Frustration with SQLAlchamey led to creating a custom python ORM which provides way faster query executions + more custom query building. Nowhere is this more apparent than in the `block` object which has embeddings fields that require special mapping to and from MariaDB. This ORM is simply a Base class for each model class and a Column defintion class that each model must define (the `id` and `deleted_at` columns are implied for each model). This ORM supports all CRUD operations. Particularly, saving differentiates between insert and update statements. Finally, there is a batch operation functionality which lets you run a method against all entries in a database query in batches to avoid loading the whole database in memory.

## AgGrid Filters/Sorts to SQL Query
To support server-side filtering/sorting while using the AgGrid community edition this application has a complex process of parsing, interpreting, and then converting each applied filter/sort to valid SQL. This is all done in Java, meaning the AgGrid FilterModel and SortModel objects had to be re-created as Java classes. Ultimately, this feature helps make the UI more useful.