< [Table of Contents](./usage.md)

# General

## Common Table Buttons

The application uses a standardized set of table buttons across all editable lists, providing consistent user interaction patterns. These buttons appear on most data management pages.

![Buttons](./imgs/table_buttons.png)

### Button Functions

- **Add (+)**: Creates a new row in the table with default values. The new row is placed at the bottom and automatically enters edit mode for the first editable field.
- **Duplicate**: Creates copies of selected rows, preserving all data except for unique identifiers. Useful for creating similar entries quickly.
- **Save**: Commits all pending changes to the database. Only enabled when there are unsaved modifications.
- **Delete**: Removes selected rows after confirmation. Shows a confirmation dialog to prevent accidental deletions.

### Button States

Buttons are intelligently enabled/disabled based on the current context:
- **Save** is only enabled when there are unsaved changes
- **Add** is disabled when the grid is in an invalid state
- **Duplicate** requires at least one selected row
- **Delete** requires at least one selected row 

Select:
![Buttons](./imgs/table_buttons_with_selected.png)

Dirty Row:
![Buttons](./imgs/table_buttons_with_dirty_row.png)

## Common AgGrid Table Features

All data tables in the application use AG Grid Community Edition with consistent configuration.

### Core Features

#### Editing
- **Inline Editing**: Click any cell to edit its value directly
- **Cell Editors**: Different editor types based on data (text, number, autocomplete, large text)
- **Validation**: Built-in validation for data types and constraints

#### Selection
- **Row Selection**: Click rows to select
- **Checkbox Selection**: Optional checkbox column for bulk operations
- **Select All**: Header checkbox for selecting all visible rows

#### Filtering
- **Column Filters**: Each column has appropriate filter type (text, number, date, boolean)
- **Filter Persistence**: Filters are maintained during sorting
- **Advanced Filters**: Support for complex filter conditions and saved filter sets

#### Sorting
- **Multi-column Sorting**: Hold Shift to sort by multiple columns
- **Sort Persistence**: Sort order maintained during navigation
- **Sort Indicators**: Visual indicators show current sort direction

#### Data Management
- **Pagination**: Server-side pagination for large datasets
- **Virtual Scrolling**: Efficient handling of large row counts
- **Row Dragging**: Reorder rows by dragging (where enabled)
- **Dirty Tracking**: Visual indicators for unsaved changes

### Responsive Design
Tables automatically adapt to screen size:
- **Desktop**: Full functionality with all columns visible
- **Mobile**: Simplified layout with essential columns, reduced functionality
- **Column Pinning**: Key columns pinned on left on larger screens

### Performance Optimizations
- **Server-side Operations**: Filtering, sorting, and pagination handled by backend (some tables)
- **Lazy Loading**: Data loaded on-demand
- **Efficient Updates**: Transaction-based updates to minimize re-rendering
- **Memory Management**: Proper cleanup of subscriptions and resources

### Keyboard Shortcuts
- **Tab**: Navigate between cells
- **Enter**: Confirm edit and move to next cell
- **Escape**: Cancel current edit
- **Arrow Keys**: Navigate within grid
- **Space**: Toggle selection when focused on row
