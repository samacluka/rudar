< [Table of Contents](./usage.md)

# Batches

The Batches management system provides comprehensive oversight and control of ETL processing operations. This system enables users to monitor batch progress, manage task execution, and maintain complete audit trails of all processing activities.

## List

The Batches List interface provides a historical view of all batch operations that have been executed within the system. This serves as the central hub for monitoring processing history and accessing batch details.

![Batches List](./imgs/batches_table.png)

### Batch History Display
- **Chronological Ordering**: Batches displayed in reverse chronological order (newest first)
- **Batch Identification**: Unique batch names and IDs for tracking
- **Processing Range**: Shows start and end steps for each batch
- **Status Information**: Current status and completion metrics
- **Timestamp Information**: Creation and completion timestamps

### Batch Information
- **Batch Name**: User-defined descriptive name for the batch
- **Start Step**: Processing step where the batch began (dissection, embedding, extraction, evaluation)
- **End Step**: Processing step where the batch concluded
- **Creation Date**: When the batch was initiated
- **Duration**: Total processing time for completed batches

### Navigation Features
- **Batch Details**: Click on any batch to view comprehensive overview
- **Filtering Options**: Filter batches by date range, status, or processing steps
- **Search Functionality**: Search batch names and descriptions
- **Pagination**: Efficient navigation through large batch histories

### Batch Status Indicators
- **Completed**: Successfully finished all processing tasks
- **Failed**: Encountered errors during processing
- **Cancelled**: Intentionally stopped by user
- **In Progress**: Currently executing tasks

## Overview 

The Batch Overview interface provides real-time monitoring and control capabilities for active and completed batch operations. This comprehensive dashboard offers detailed insights into processing progress and task management.

![Batches Overview](./imgs/batches_overview.png)

### Batch Information Panel
- **Batch Details**: Complete batch configuration and parameters
- **Processing Statistics**: Comprehensive metrics on batch performance
- **Resource Utilization**: Information about worker node usage
- **Timing Information**: Detailed timing data for each processing stage

### Progress Monitoring

#### Real-time Progress Tracking
- **Overall Progress**: Visual progress bar showing completion percentage
- **Task Status Distribution**: Breakdown of completed, failed, cancelled, and remaining tasks
- **Processing Rate**: Real-time metrics on task processing speed
- **Estimated Completion**: Time estimates for batch completion

#### Progress Calculations
- **Completion Formula**: `(completed + failed + cancelled) / total * 100`
- **Task Counting**: Accurate counting of all task states
- **Progress Updates**: Real-time updates as tasks change status
- **Performance Metrics**: Processing speed and efficiency indicators

#### Visual Indicators
- **Progress Bar**: linear progress indication
- **Status Icons**: Visual representations of task states
- **Percentage Display**: Numerical progress indication
- **Time Estimates**: Completion time predictions

### Batch Cancellation

#### Batch-Level Cancellation
- **Stop All Tasks**: Immediately cancels all tasks in the batch
- **Graceful Shutdown**: Allows running tasks to complete current operations
- **Resource Cleanup**: Proper cleanup of allocated resources
- **Status Updates**: Updates batch status to cancelled

#### Cancellation Process
- **Confirmation Dialog**: Requires user confirmation before cancellation
- **Impact Assessment**: Shows impact of cancellation on processing
- **Rollback Considerations**: There is no way to rollback this processing.
- **Audit Trail**: Complete record of cancellation actions

#### Cancellation Effects
- **Task Termination**: Stops all pending and running tasks
- **Resource Release**: Frees up worker node resources
- **Status Updates**: Updates all related status information
- **Notification System**: Alerts users to cancellation completion

### Task Cancellation

#### Individual Task Management
- **Task Selection**: Select specific tasks for cancellation
- **Bulk Operations**: Cancel multiple tasks simultaneously
- **Selective Cancellation**: Cancel undesirable tasks selectively
- **Impact Analysis**: Shows impact of task cancellation

#### Task States and Cancellation
- **Queued Tasks**: Easily cancelled before execution begins
- **Running Tasks**: Graceful interruption of current operations
- **Failed Tasks**: Option to cancel retry attempts
- **Completed Tasks**: Cannot be cancelled (already finished)

#### Cancellation Workflow
- **Selection Interface**: Intuitive task selection interface
- **Confirmation Process**: Multi-step confirmation for safety
- **Progress Tracking**: Real-time updates on cancellation progress
- **Result Notification**: Confirmation of completed cancellations

### Presentation of Steps Executed

#### Processing Steps Overview
The system tracks four main processing steps in the ETL pipeline:

1. **Report Dissection**: PDF document analysis and text extraction
2. **Embedding Generation**: Vector embedding creation for text blocks
3. **Answers Extraction**: LLM-based parameter extraction from documents
4. **Expression Evaluation**: Mathematical calculation of derived values

#### Step Status Indicators
- **Completed**: Step successfully finished for all tasks
- **In Progress**: Step currently executing for some tasks
- **Failed**: Step encountered errors during execution
- **Not Started**: Step not yet begun for this batch

### List of Prompts for the Given Batch

#### Prompt Configuration Display
- **Individual Prompts**: Lists all prompts selected for processing
- **Prompt Order**: Shows the order of prompt execution

### List of Tasks

#### Task Management Interface
- **Task Grid**: Comprehensive grid showing all tasks in the batch
- **Task Details**: Detailed information about each task
- **Task Status**: Current status of each task (queued, executing, completed, failed, cancelled)

#### Task Information
- **Report Association**: Shows which report each task is processing
- **Current Step**: Indicates which processing step the task is on
- **Processing Time**: Shows how long each task has been processing

#### Task Operations
- **Task Selection**: Select individual or multiple tasks for operations
- **Task Cancellation**: Cancel selected tasks as needed
- **Task Review**: Mark tasks as reviewed after validation

#### Task Status Management
- **Status Updates**: Real-time updates of task status changes
- **Status History**: Complete history of status changes for each task
- **Error Tracking**: Detailed error information for failed tasks
- **Performance Metrics**: Processing performance and cost data for each task

### Advanced Features

#### Real-time Log Streaming
- **Live Logs**: Real-time streaming of processing logs
- **Log Filtering**: Filter logs by severity, source, or content
- **Log Search**: Search within log streams for specific information
- **Log Export**: Export logs for external analysis

### Best Practices

#### Batch Management
- **Clear Naming**: Use descriptive names for easy identification
- **Appropriate Sizing**: Create batches of appropriate size for optimal processing
- **Resource Planning**: Plan resource allocation for batch processing
- **Monitoring**: Regular monitoring of batch progress and performance

#### Task Management
- **Regular Review**: Regularly review task status and progress
- **Error Handling**: Promptly address task errors and failures
- **Resource Optimization**: Optimize task distribution across workers
- **Quality Assurance**: Implement quality control procedures

#### Performance Optimization
- **Batch Sizing**: Optimize batch sizes for best performance
- **Worker Allocation**: Efficiently allocate tasks to available workers
- **Step Configuration**: Configure processing steps for optimal flow
- **Monitoring**: Continuous monitoring for performance optimization