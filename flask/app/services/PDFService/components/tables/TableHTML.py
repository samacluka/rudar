class BaseElem:
    def __init__(self, tag=None, bbox=None, props=None, children=None):
        self._tag = tag
        self._bbox = bbox or []
        self._props = props or {}
        self._children = children or []
    
    @property
    def tag(self):
        return self._tag
    
    @tag.setter
    def tag(self, val):
        self._tag = val
        
    @property
    def bbox(self):
        return self._bbox
    
    @bbox.setter
    def bbox(self, val):
        self._bbox = val
    
    @property
    def props(self):
        return self._props
    
    @props.setter
    def props(self, val):
        self._props = val
        
    @property
    def children(self):
        return self._children
    
    @children.setter
    def children(self, val):
        self._children = val

    def add_child(self, child):
        self._children.append(child)

    def render(self, content=None):
        tag = self._tag
        content = content or "".join(child.render() for child in self._children)
        props = " ".join(f'{key}="{val}"' if key is not None and val is not None else '' for key, val in self._props.items()).strip()
        props = f' {props}' if len(props) > 0 else ""
        return f"<{tag}{props}>{content}</{tag}>"


class Table(BaseElem):
    def __init__(self, bbox=None, props=None, children=None):
        super().__init__("table", bbox, props, children)


class THead(BaseElem):
    def __init__(self, bbox=None, props=None, children=None):
        super().__init__("thead", bbox, props, children)


class TBody(BaseElem):
    def __init__(self, bbox=None, props=None, children=None):
        super().__init__("tbody", bbox, props, children)


class TR(BaseElem):
    def __init__(self, bbox=None, props=None, children=None):
        super().__init__("tr", bbox, props, children)


class TD(BaseElem):
    def __init__(self, bbox=None, props=None, content=""):
        super().__init__("td", bbox, props)
        self.content = content

    def render(self):
        return super().render(self.content)


class TH(BaseElem):
    def __init__(self, bbox=None, props=None, content=""):
        super().__init__("th", bbox, props)
        self.content = content
        
    def render(self):
        return super().render(self.content)


class TableGraph:
    def __init__(self, dict_cells=[]):
        # Initialize cells
        dict_cells = sorted(dict_cells, key=lambda cell: (cell['bbox'][1], cell['bbox'][0]))
        self.cells = [
            Cell(i, dc['bbox'], dc['cell text'], dc.get('column header', False))
            for i, dc in enumerate(dict_cells)
        ]
        
        self.calculate_grid_structure()
        self.calculate_spans()
        
        self.single_row = len(self.grid) == 1
        self.single_column = len(self.grid) > 0 and len(self.grid[0]) == 1
        
        num_populated_cells = sum(1 for cell in self.cells if len(cell.content.strip()) > 0)
        num_total_cells = len(self.cells)
        self.is_empty = num_populated_cells <= 1
        self.mostly_empty = (num_populated_cells / num_total_cells) < 0.25
                    
    def draw_grid(self):
        """Visually represent the table's grid structure."""
        if not hasattr(self, 'grid') or not self.grid:
            print("Grid structure has not been calculated.")
            return

        # Get the number of rows and columns in the grid
        num_rows = len(self.grid)
        num_cols = len(self.grid[0]) if self.grid else 0

        # Generate the grid representation
        grid_representation = ""
        for row in range(num_rows):
            row_cells = []
            for col in range(num_cols):
                cell = self.grid[row][col]
                if cell:
                    # Show cell ID or some identifier
                    row_cells.append(f"{cell.ID:3}")
                else:
                    row_cells.append("   ")  # Empty cell
            grid_representation += "|".join(row_cells) + "\n"

        # Print the grid structure
        print("Cell Content:")
        for cell in self.cells:
            print(f"{cell.ID:3} = {cell.content}")
            
        print()
        print("Grid Structure:")
        print(f"\n\n{grid_representation}\n\n")

    def calculate_grid_structure(self):
        """Calculate the grid structure of the table with overlap handling using dynamic thresholds."""
        # Calculate average cell height and width for dynamic thresholds
        total_height = sum(cell.height for cell in self.cells)
        total_width = sum(cell.width for cell in self.cells)
        avg_height = total_height / len(self.cells)
        avg_width = total_width / len(self.cells)

        # Define dynamic thresholds based on average cell sizes
        y_threshold = avg_height * 0.25  # % of average cell height
        x_threshold = avg_width * 0.25   # % of average cell width

        # Extract and normalize unique y-coordinates (rows) and x-coordinates (columns)
        y_coords = sorted(set(coord for cell in self.cells for coord in (cell.bbox[1], cell.bbox[3])))
        x_coords = sorted(set(coord for cell in self.cells for coord in (cell.bbox[0], cell.bbox[2])))

        # Merge close coordinates within the dynamic thresholds
        def merge_coordinates(coords, threshold):
            merged = []
            for coord in coords:
                if not merged or abs(coord - merged[-1]) > threshold:
                    merged.append(coord)
            return merged

        y_coords = merge_coordinates(y_coords, y_threshold)
        x_coords = merge_coordinates(x_coords, x_threshold)

        # Create the grid mapping
        self.grid = [[None for _ in range(len(x_coords) - 1)] for _ in range(len(y_coords) - 1)]

        # Assign cells to grid positions
        for cell in self.cells:
            # Find the row and column indices, accounting for overlaps
            row_start = next(i for i, y in enumerate(y_coords) if abs(y - cell.bbox[1]) <= y_threshold)
            row_end = next(i for i, y in enumerate(y_coords) if abs(y - cell.bbox[3]) <= y_threshold)
            col_start = next(i for i, x in enumerate(x_coords) if abs(x - cell.bbox[0]) <= x_threshold)
            col_end = next(i for i, x in enumerate(x_coords) if abs(x - cell.bbox[2]) <= x_threshold)

            # Assign the cell to the grid positions it occupies
            for row in range(row_start, row_end):
                for col in range(col_start, col_end):
                    self.grid[row][col] = cell
             
    def calculate_spans(self):
        """Calculate rowspan and colspan for each cell."""
        # Reset rowspan and colspan for all cells
        for cell in self.cells:
            cell.rowspan = 1
            cell.colspan = 1

        # Iterate through the grid and calculate spans
        visited = set()
        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                cell = self.grid[row][col]
                if cell and cell not in visited:
                    # Calculate rowspan
                    row_end = row + 1
                    while row_end < len(self.grid) and self.grid[row_end][col] == cell:
                        row_end += 1
                    cell.rowspan = row_end - row

                    # Calculate colspan
                    col_end = col + 1
                    while col_end < len(self.grid[row]) and self.grid[row][col_end] == cell:
                        col_end += 1
                    cell.colspan = col_end - col

                    # Mark this cell as visited
                    visited.add(cell)
                    
        self.normalize_spans()
                    
    def normalize_spans(self):
        """
        Normalize rowspan and colspan values for rows and columns where all cells have the same span.
        If all cells in a row have the same rowspan, set their rowspan to None.
        If all cells in a column have the same colspan, set their colspan to None.
        """
        if not hasattr(self, 'grid') or not self.grid:
            return

        # Normalize rowspan for rows
        for row in range(len(self.grid)):
            # Find the first non-None cell in the row
            first_cell = next((cell for cell in self.grid[row] if cell is not None), None)
            if first_cell is None:
                continue
            uniform_rowspan = first_cell.rowspan

            # Check if all non-None cells in the row have the same rowspan
            is_uniform_rowspan = all(
                cell is not None and cell.rowspan == uniform_rowspan
                for cell in self.grid[row]
            )

            # If uniform, set rowspan to None for all non-None cells in the row
            if is_uniform_rowspan:
                for cell in self.grid[row]:
                    if cell is not None:
                        cell.rowspan = None

        # Normalize colspan for columns
        for col in range(len(self.grid[0])):
            # Find the first non-None cell in the column
            first_cell = next((self.grid[row][col] for row in range(len(self.grid)) if self.grid[row][col] is not None), None)
            if first_cell is None:
                continue
            uniform_colspan = first_cell.colspan

            # Check if all non-None cells in the column have the same colspan
            is_uniform_colspan = all(
                self.grid[row][col] is not None and self.grid[row][col].colspan == uniform_colspan
                for row in range(len(self.grid))
            )

            # If uniform, set colspan to None for all non-None cells in the column
            if is_uniform_colspan:
                for row in range(len(self.grid)):
                    cell = self.grid[row][col]
                    if cell is not None:
                        cell.colspan = None

    def to_html(self):
        """
        Converts the TableGraph into an HTML table structure using the grid attribute,
        ensuring proper placement of spanning cells across rows and columns.
        """
        if self.single_row or self.single_column or self.is_empty or self.mostly_empty:
            print(f'Failed to generate table: {"Single Row" if self.single_row else ""} {"Single Column" if self.single_column else ""} {"Is Empty" if self.is_empty else ""} {"Mostly Empty" if self.mostly_empty else ""}')
            self.draw_grid()
            return None
        
        table = Table(props={'border': 1})
        thead = THead()
        tbody = TBody()
        
        visited = set()  # Track visited cells to avoid duplicate rendering
        
        for row_idx, row in enumerate(self.grid):
            tr = TR()
            for col_idx, cell in enumerate(row):
                if cell and (cell not in visited):
                    props = {}
                    
                    if cell.rowspan and cell.rowspan > 1:
                        props['rowspan'] = cell.rowspan
                    if cell.colspan and cell.colspan > 1:
                        props['colspan'] = cell.colspan
                    
                    # Mark spanned cells as visited
                    for r in range(row_idx, row_idx + (cell.rowspan or 1)):
                        for c in range(col_idx, col_idx + (cell.colspan or 1)):
                            visited.add(self.grid[r][c])
                    
                    cell_tag = TH if cell.is_header else TD
                    tr.add_child(cell_tag(content=cell.content, props=props))
            
            # Add row to the appropriate section
            if any(cell and cell.is_header for cell in row):
                thead.add_child(tr)
            else:
                tbody.add_child(tr)
        
        # Assemble the table
        if thead.children:
            table.add_child(thead)
        table.add_child(tbody)
        
        return table.render()

class Cell:    
    def __init__(self, ID=None, bbox=[], content="", is_header=False):
        if ID is None:
            raise ValueError('ID cannot be none')
            
        self.ID = ID
        self.bbox = bbox
        self.content = content
        self.is_header = is_header
        
        self.height = bbox[3] - bbox[1]
        self.width = bbox[2] - bbox[0]
        
        self.rowspan = None
        self.colspan = None
    