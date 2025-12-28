import logging
logger = logging.getLogger(__name__)

import numpy as np
import cv2

class BaseElem:
    def __init__(self, tag=None, bbox=None, props=None, children=None):
        self.tag = tag
        self.bbox = bbox or []
        self.props = props or {}
        self.children = children or []

    def add_child(self, child):
        self.children.append(child)

    def render(self, content=None):
        tag = self.tag
        content = content or "".join(child.render() for child in self.children)
        props = " ".join(f'{key}="{val}"' if key is not None and val is not None else '' for key, val in self.props.items()).strip()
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

class Grid:
    def __init__(self, dict_cells=[]):
        # Initialize cells
        dict_cells = sorted(dict_cells, key=lambda cell: (cell['bbox'][1], cell['bbox'][0]))
        self.cells = [
            Cell(i, dc['bbox'], dc['cell text'], dc.get('column header', False))
            for i, dc in enumerate(dict_cells)
        ]
        
        num_populated_cells = sum(1 for cell in self.cells if len(cell.content.strip()) > 0)
        num_total_cells = len(self.cells)
        self.mostly_empty = (num_populated_cells / num_total_cells) < 0.25
        self.single_row = False
        self.single_column = False
        
        if not self.mostly_empty:
            self.calculate_grid_structure()
            self.normalize_spans()
            self.calculate_spans()
        
            self.single_row = len(self.grid) == 1
            self.single_column = len(self.grid) > 0 and len(self.grid[0]) == 1
                    
    def _print_grid(self):
        """Visually represent the table's grid structure."""
        if not hasattr(self, 'grid') or not self.grid:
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

    def _draw_bboxes(self, save_path, color=0, thickness=2):
        """
        Draws bounding boxes for each cell's bbox and saves the image.
        Also draws the text within each bbox representing the cell's content.
        
        :param cells: List of Cell objects, each with a bbox attribute [x0, y0, x1, y1] and a content attribute.
        :param save_path: Path to save the generated image.
        :param color: Color of the bounding box and text (grayscale intensity).
        :param thickness: Thickness of the bounding box lines.
        """
        if not hasattr(self, 'cells') or not self.cells:
            return
        
        # scale image
        scale = 1000
        bbox_map = lambda bbox: [int(b * scale) for b in bbox] if isinstance(bbox, (list, tuple)) else bbox
        
        # Determine image size based on max bbox dimensions
        max_width = 0
        max_height = 0
        for cell in self.cells:
            bbox = bbox_map(cell.bbox)
            if max_width < bbox[2]:
                max_width = int(bbox[2] * 1.1)
            if max_height < bbox[3]:
                max_height = int(bbox[3] * 1.1)
        
        # Create a blank grayscale image
        image = np.ones((max_height, max_width), dtype=np.uint8) * 255
        
        for cell in self.cells:
            try:
                x0, y0, x1, y1 = bbox_map(cell.bbox)
                cv2.rectangle(image, (x0, y0), (x1, y1), color, thickness)
                
                # Put the text inside the bbox
                text = str(cell.content)
                font = cv2.FONT_HERSHEY_SIMPLEX
                font_scale = 0.25
                text_thickness = 1
                text_size = cv2.getTextSize(text, font, font_scale, text_thickness)[0]
                text_x = x0 + int((x1-x0)*0.1)
                text_y = y0 + int((y1-y0)*0.1 + text_size[1]) 
                cv2.putText(image, text, (text_x, text_y), font, font_scale, color, text_thickness)
            except Exception as e:
                print()
        
        # Save the image
        cv2.imwrite(save_path, image)

    def calculate_grid_structure(self):
        """Calculate the grid structure of the table with overlap handling using dynamic thresholds."""
        # Calculate average cell height and width for dynamic thresholds
        total_height = sum(cell.height for cell in self.cells)
        total_width = sum(cell.width for cell in self.cells)
        avg_height = total_height / len(self.cells)
        avg_width = total_width / len(self.cells)

        # Define dynamic thresholds based on average cell sizes
        y_threshold = avg_height * 0.1  # % of average cell height
        x_threshold = avg_width * 0.1   # % of average cell width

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
             
    def normalize_spans(self):
        """
        Normalize the grid structure by removing redundant rows or columns that are identical to their adjacent counterparts.
        This ensures that True spanning situations are preserved while simplifying the grid.
        """
        if not hasattr(self, 'grid') or not self.grid:
            return

        # Normalize rows
        row = 0
        while row < len(self.grid) - 1:
            # Check if the current row is identical to the next row
            if self.grid[row] == self.grid[row + 1]:
                # Remove the next row (row + 1) since it's identical to the current row
                del self.grid[row + 1]
            else:
                # Move to the next row only if no deletion occurred
                row += 1

        # Normalize columns
        col = 0
        while col < len(self.grid[0]) - 1:
            # Check if the current column is identical to the next column
            is_identical_column = all(
                self.grid[row][col] == self.grid[row][col + 1]
                for row in range(len(self.grid))
            )
            if is_identical_column:
                # Remove the next column (col + 1) since it's identical to the current column
                for row in range(len(self.grid)):
                    del self.grid[row][col + 1]
            else:
                # Move to the next column only if no deletion occurred
                col += 1
             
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
                
    def to_html(self):
        """
        Converts the TableGraph into an HTML table structure using the grid attribute,
        ensuring proper placement of spanning cells across rows and columns.
        """
        if self.single_row or self.single_column or self.mostly_empty:
            print(f'Failed to generate table: {"Single Row" if self.single_row else ""} {"Single Column" if self.single_column else ""} {"Mostly Empty" if self.mostly_empty else ""}')
            self._print_grid()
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
        
        html = table.render()
        logger.info("Found table: <br/>" + html)
        return html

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