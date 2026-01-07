# Reports

## List
### Filtering
The filtering system operates entirely on the server side, ensuring efficient handling of large document collections:

- **Column-Based Filters**: Each column supports appropriate filter types (text, number, date, boolean)
- **Complex Conditions**: Support for multiple filter conditions with AND/OR logic
- **Performance Optimization**: Server-side processing eliminates client-side performance issues
- **Real-time Updates**: Filters apply immediately without page reloads

#### Filter Types by Column
- **General Info**: Name, ignore status, notes (text filters)
- **Parameters**: Dynamic filters based on defined parameters (number, text, date, boolean)
- **Expressions**: Filters for calculated expression results (number filters)
- **Validation**: Filters for verification status (boolean filters)

#### Filter Management
- **Quick Filter**: Global search across all columns
- **Column Filters**: Individual column filtering with type-specific controls
- **Filter Persistence**: Filters maintained during navigation and pagination
- **Clear Filters**: One-click filter reset functionality

### Saving Filters

#### Manage Filters Dialog
The system provides sophisticated filter management capabilities:

- **Save Current Filters**: Store complex filter configurations for reuse
- **Named Filters**: Assign descriptive names to saved filter sets
- **Favorite Filters**: Mark frequently used filters as favorites
- **Filter Sharing**: Share filter configurations with other users
- **Quick Access**: Rapidly apply saved filters from dropdown menu

#### Filter Features
- **Export/Import**: Transfer filter configurations between systems
- **Version Control**: Track changes to filter definitions
- **Usage Analytics**: Monitor filter effectiveness and usage patterns
- **Auto-suggest**: Intelligent filter suggestions based on usage history

### Batch Creation 

#### Run Batch Dialog
The batch creation modal provides comprehensive control over ETL processing operations:

#### Target Selection
- **Filtered Reports**: Process all reports matching current filters
- **Selected Reports**: Process only manually selected reports
- **Report Count**: Display of reports that will be processed
- **Selection Validation**: Ensures valid selection before processing

#### Processing Configuration
- **Start Step**: Choose processing starting point (dissection, embedding, extraction, evaluation)
- **End Step**: Define processing endpoint for partial runs
- **Worker Selection**: Choose specific worker node for processing
- **Prompt Selection**: Select which prompt groups to use for extraction

#### Advanced Options
- **Parameter Filtering**: Include only specific parameters in processing
- **Expression Evaluation**: Configure expression calculation settings
- **Quality Control**: Set validation and verification requirements
- **Resource Management**: Optimize resource allocation for processing

#### Batch Management
- **Batch Naming**: Assign descriptive names for tracking
- **Priority Setting**: Set processing priority levels
- **Scheduling**: Schedule batch processing for optimal times
- **Monitoring**: Real-time progress tracking and status updates

### Upload/Download Buttons

#### Upload Functionality
The upload system provides robust PDF document ingestion:

- **Drag-and-Drop**: Intuitive file upload interface
- **Multiple Files**: Upload up to 10 PDFs simultaneously
- **File Validation**: Automatic validation of PDF file formats
- **Duplicate Detection**: Checks for existing reports by filename

#### Duplicate Handling
- **Detection Alert**: Warns when duplicate filenames are detected
- **Re-upload Option**: Allows replacement of existing reports
- **Version Management**: Maintains version history for documents
- **Conflict Resolution**: Provides options for handling duplicates

#### Download Functionality
- **Selected Downloads**: Download selected reports as original PDFs
- **Batch Downloads**: Download multiple reports simultaneously
- **Original Format**: Downloads preserve original document formatting
- **Metadata Preservation**: Maintains document metadata during download

#### File Management
- **Storage Location**: Configurable file storage directories
- **File Organization**: Automatic organization by upload date or category
- **Cleanup Tools**: Tools for managing storage space and old files
- **Backup Integration**: Integration with backup systems for data protection

## Results

The Results interface provides comprehensive viewing and editing capabilities for processed report data, organized into three main tabs for different data types.

### Three Tabs

#### Tab 1: Parameters and Answers
- **Parameter Display**: Shows all extracted parameters with their values
- **LLM Answers**: Displays responses to all prompts
- **Parameter Values**: Shows extracted numerical, text, date, and boolean values
- **Verification Status**: Indicates which parameters have been verified

#### Tab 2: Evaluated Expressions
- **Expression Results**: Shows calculated expression values
- **Mathematical Derivatives**: Displays derived calculations from parameters
- **Error Information**: Shows calculation errors and warnings
- **Unit Conversions**: Displays converted values in target units

#### Tab 3: Report Blocks
- **Text Content**: Shows all text blocks extracted from the PDF
- **Page References**: Approximate page numbers for each block
- **Embedding Information**: Indicates which blocks have vector embeddings
- **Search Capability**: Full-text search within document content

### Prompt Groups

#### Group-Based Organization
- **Group Selection**: Click on prompt groups to filter answers by category
- **Dynamic Loading**: Answers load on-demand for each group
- **Progressive Disclosure**: Shows relevant answers based on group selection
- **Context Switching**: Easy navigation between different prompt categories

#### Group Management
- **Group Filtering**: Quickly find specific types of answers
- **Batch Operations**: Perform actions on all answers in a group
- **Quality Control**: Group-level verification and validation
- **Analytics**: Group-specific statistics and metrics

### Answer Editing

#### Interactive Editing
- **Double-Click Activation**: Double-click any answer to enter edit mode
- **Rich Text Editing**: Comprehensive editor for answer modification
- **Context Preservation**: Maintains original context during editing
- **Change Tracking**: Tracks modifications for audit purposes

#### Editing Features
- **Format Preservation**: Maintains original formatting when possible
- **Validation**: Real-time validation of edited answers
- **Auto-Save**: Automatic saving of changes to prevent data loss
- **Undo/Redo**: Full editing history with undo/redo capability

#### Quality Assurance
- **Edit Reasons**: Require justification for significant changes
- **Review Process**: Optional review workflow for edited answers
- **Version History**: Complete history of answer modifications
- **Impact Analysis**: Shows impact of changes on dependent calculations

### Found Parameters Dropdown

#### Parameter Display
- **Extracted Values**: Shows parameters found by LLM extraction
- **Data Types**: Displays values in appropriate formats (number, text, date, boolean)
- **Unit Information**: Shows units and conversion information
- **Confidence Levels**: Indicates extraction confidence when available

#### Parameter Editing
- **Double-Click Editing**: Edit parameter values directly in the interface
- **Type Validation**: Ensures edited values match parameter data types
- **Unit Conversion**: Automatic conversion between compatible units
- **Range Validation**: Validates values against expected ranges

#### Parameter Management
- **Missing Values**: Handles parameters that weren't found in the document
- **Multiple Values**: Manages parameters with multiple extracted values
- **Quality Flags**: Flags parameters that need review or verification
- **Export Options**: Export parameter data for external analysis

### Verification

#### Verification System
- **Toggle Verification**: Click verification button to mark answers as correct
- **Prevent Re-processing**: Verified answers are protected from re-extraction
- **Quality Assurance**: Ensures data integrity through verification workflow
- **Audit Trail**: Complete record of verification actions

#### Verification Benefits
- **Data Stability**: Prevents accidental overwriting of verified data
- **Processing Efficiency**: Skips verified items in subsequent processing runs
- **Quality Control**: Maintains high data quality standards
- **Compliance**: Supports regulatory compliance requirements

#### Verification Workflow
- **Initial Review**: Review extracted answers for accuracy
- **Verification Decision**: Mark answers as verified or flag for correction
- **Documentation**: Document verification decisions and reasoning
- **Ongoing Maintenance**: Periodic review of verification status

### Related Texts

#### Context Display
- **Source Text**: Shows the text passages that informed LLM answers
- **Relevance Scoring**: Indicates relevance of each text passage to the answer
- **Location Information**: Shows where in the document the text was found
- **Highlighting**: Visual emphasis of relevant text sections

#### Text Analysis
- **Similarity Scores**: Shows vector similarity between question and text
- **Multiple Sources**: Displays multiple relevant text passages when available
- **Context Windows**: Shows surrounding text for additional context
- **Confidence Indicators**: Visual indicators of answer confidence

#### Navigation Features
- **Text Navigation**: Easy navigation between related text passages
- **Expandable View**: Detailed view of longer text passages
- **Search Within**: Search functionality within related texts
- **Export Options**: Export relevant texts for external analysis

### All Report Content

#### Document Structure
- **Block Organization**: Content organized into logical text blocks
- **Page References**: Approximate page numbers for content location
- **Hierarchical View**: Shows document structure and organization
- **Navigation Aids**: Tools for navigating large documents

#### Interactive Features
- **Click to Expand**: Click on any text block for detailed viewing
- **Reading Mode**: Optimized display for comfortable reading
- **Search Functionality**: Full-text search within document content
- **Annotation Tools**: Tools for highlighting and note-taking

#### Content Management
- **Text Quality**: Indicators of text extraction quality
- **Embedding Status**: Shows which blocks have been processed for embeddings
- **Processing Information**: Metadata about text processing and analysis
- **Export Options**: Various export formats for document content