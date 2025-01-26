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
        props = " ".join(f'{key}="{val}"' if key is not None and val is not None else '' for key, val in self._props.items())
        props = f' {props}' if len(props.strip()) > 0 else ""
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
        self.cells = [
            Cell(i, dc['bbox'], dc['cell text'], dc.get('column header', False))
            for i, dc in enumerate(dict_cells)
        ]

        # Sort cells by top-to-bottom, then left-to-right
        self.is_empty = all(len(cell.content.strip()) == 0 for cell in self.cells)
        self.single_celled = len(self.cells) == 1
        
        if not (self.is_empty or self.single_celled):
            self.cells = sorted(self.cells, key=lambda cell: (cell.bbox[1], cell.bbox[0]))
            self.determine_relationships()
            self.calculate_spans()
    
    def determine_relationships(self):
        """Determine relationships (top, right, bottom, left) between all cells."""
        for cell in self.cells:
            for other in self.cells:
                if cell == other:
                    continue

                if cell.is_top_adjacent(other) and cell.is_horizontally_aligned_with(other):
                    cell.add_above(other)
                if cell.is_right_adjacent(other) and cell.is_vertically_aligned_with(other):
                    cell.add_right(other)
                if cell.is_bottom_adjacent(other) and cell.is_horizontally_aligned_with(other):
                    cell.add_below(other)
                if cell.is_left_adjacent(other) and cell.is_vertically_aligned_with(other):
                    cell.add_left(other)
    
    def calculate_spans(self):
        """Calculate the rowspan and colspan for each cell, considering spans of neighbors and propagating updates."""
    
        updated = True
        while updated:  # Repeat until no further updates are required
            updated = False
    
            for cell in self.cells:
                # Calculate rowspan based on all vertically aligned "down" cells
                max_rowspan = 1
                for below_cell in cell.down:
                    if cell.is_vertically_aligned_with(below_cell):
                        max_rowspan = max(max_rowspan, 1 + below_cell.rowspan)
                if max_rowspan != cell.rowspan:
                    cell.rowspan = max_rowspan
                    updated = True
    
                # Calculate colspan based on all horizontally aligned "right" cells
                max_colspan = 1
                for right_cell in cell.right:
                    if cell.is_horizontally_aligned_with(right_cell):
                        max_colspan = max(max_colspan, 1 + right_cell.colspan)
                if max_colspan != cell.colspan:
                    cell.colspan = max_colspan
                    updated = True


        """
        A brand-new holistic algorithm to build an accurate table graph structure.
        This algorithm combines:
        - Row and column span calculation based on normalized dimensions.
        - Logical grouping of cells into rows and columns based on adjacency and overlap.
        - Construction of a graph structure that connects cells spatially.
        """
        # Step 1: Compute global minimum dimensions for normalization
        min_height = min(cell.height() for cell in self.cells)
        min_width = min(cell.width() for cell in self.cells)

        # Step 2: Calculate row and column spans for each cell
        for cell in self.cells:
            cell.rowspan = max(1, round(cell.height() / min_height))
            cell.colspan = max(1, round(cell.width() / min_width))

        # Step 3: Group cells into rows based on vertical alignment
        rows = []
        unprocessed_cells = set(self.cells)

        while unprocessed_cells:
            current_row = []
            remaining_cells = list(unprocessed_cells)

            # Define the row range based on the first unprocessed cell
            first_cell = remaining_cells[0]
            row_top = first_cell.bbox[1]
            row_bottom = first_cell.bbox[3]

            for cell in remaining_cells:
                cell_top, cell_bottom = cell.bbox[1], cell.bbox[3]

                # Check if the cell falls within the row's vertical range
                if (cell_top < row_bottom and cell_bottom > row_top):
                    current_row.append(cell)

                    # Update the row range to include this cell's vertical extent
                    row_top = min(row_top, cell_top)
                    row_bottom = max(row_bottom, cell_bottom)

            # Add the sorted row to rows and remove processed cells
            current_row = sorted(current_row, key=lambda c: c.bbox[0])
            rows.append(current_row)
            unprocessed_cells -= set(current_row)

        # Step 4: Build graph connections between cells
        for row in rows:
            for i, cell in enumerate(row):
                # Connect horizontally (left and right)
                if i > 0:
                    cell.left = row[i - 1]
                    row[i - 1].right = cell

                # Connect vertically (above and below)
                for other_row in rows:
                    if other_row == row:
                        continue
                    for other_cell in other_row:
                        if cell.is_vertically_aligned_with(other_cell):
                            if other_cell.bbox[1] < cell.bbox[1]:
                                cell.above = other_cell
                                other_cell.below = cell
                            elif other_cell.bbox[1] > cell.bbox[1]:
                                cell.below = other_cell
                                other_cell.above = cell

        return rows

    def to_html(self):
        """
        Converts the TableGraph into an HTML table structure and renders it.
        """
        if self.is_empty or self.single_celled:
            return None
        
        # Create the root table element
        table = Table(props={'border': 1})
        
        # Separate header and body cells
        headers = [cell for cell in self.cells if cell.is_header]
        body_cells = [cell for cell in self.cells if not cell.is_header]
    
        # Create thead and tbody
        thead = THead()
        tbody = TBody()
    
        # Add rows to thead
        if headers:
            header_rows = {}
            for header in headers:
                props={"rowspan": header.rowspan if header.rowspan > 1 else None, "colspan": header.colspan if header.colspan > 1 else None}
                row_idx = header.bbox[1]  # Use the top coordinate as the row identifier
                if row_idx not in header_rows:
                    header_rows[row_idx] = TR()
                th = TH(bbox=header.bbox, content=header.content, props=props)
                header_rows[row_idx].add_child(th)
            for row in sorted(header_rows.keys()):  # Sort rows by vertical position
                thead.add_child(header_rows[row])
    
        # Add rows to tbody
        if body_cells:
            body_rows = {}
            for cell in body_cells:
                props={"rowspan": cell.rowspan if cell.rowspan > 1 else None, "colspan": cell.colspan if cell.colspan > 1 else None}
                row_idx = cell.bbox[1]  # Use the top coordinate as the row identifier
                if row_idx not in body_rows:
                    body_rows[row_idx] = TR()
                td = TD(bbox=cell.bbox, content=cell.content, props=props)
                body_rows[row_idx].add_child(td)
            for row in sorted(body_rows.keys()):  # Sort rows by vertical position
                tbody.add_child(body_rows[row])
    
        # Assemble the table
        table.add_child(thead)
        table.add_child(tbody)
    
        # Render and return the HTML
        return table.render()


class Cell:
    threshold = 5
    
    @staticmethod
    def is_adjacent(coord1, coord2):
        return abs(float(coord1) - float(coord2)) <= Cell.threshold
    
    def __init__(self, ID=None, bbox=[], content="", is_header=False):
        if ID is None:
            raise ValueError('ID cannot be none')
            
        self.ID = ID
        self.bbox = bbox
        self.content = content
        self.is_header = is_header
        
        self.up = []
        self.right = []
        self.down = []
        self.left = []
        
        self.rowspan = 1
        self.colspan = 1
        
    def add_above(self, cell):
        # Add to the "up" array, sorted by left-to-right order (bbox[0])
        index = next((i for i, c in enumerate(self.up) if c.bbox[0] > cell.bbox[0]), len(self.up))
        self.up.insert(index, cell)
    
    def add_right(self, cell):
        # Add to the "right" array, sorted by top-to-bottom order (bbox[1])
        index = next((i for i, c in enumerate(self.right) if c.bbox[1] > cell.bbox[1]), len(self.right))
        self.right.insert(index, cell)
    
    def add_below(self, cell):
        # Add to the "down" array, sorted by left-to-right order (bbox[0])
        index = next((i for i, c in enumerate(self.down) if c.bbox[0] > cell.bbox[0]), len(self.down))
        self.down.insert(index, cell)
    
    def add_left(self, cell):
        # Add to the "left" array, sorted by top-to-bottom order (bbox[1])
        index = next((i for i, c in enumerate(self.left) if c.bbox[1] > cell.bbox[1]), len(self.left))
        self.left.insert(index, cell)

        
    def height(self):
        return self.bbox[3] - self.bbox[1]
        
    def width(self):
        return self.bbox[2] - self.bbox[0]
    
    
    def is_vertically_aligned_with(self, other):
        """Check if this cell is vertically aligned with another cell."""
        return not (self.bbox[2] <= other.bbox[0] or self.bbox[0] >= other.bbox[2])

    def is_horizontally_aligned_with(self, other):
        """Check if this cell is vertically aligned with another cell."""
        return not (self.bbox[3] <= other.bbox[1] or self.bbox[1] >= other.bbox[3])

    
    def is_left_adjacent(self, cell):
        return Cell.is_adjacent(self.bbox[0], cell.bbox[2])
    
    def is_top_adjacent(self, cell):
        return Cell.is_adjacent(self.bbox[1], cell.bbox[3])
    
    def is_right_adjacent(self, cell):
        return Cell.is_adjacent(self.bbox[2], cell.bbox[0])
    
    def is_bottom_adjacent(self, cell):
        return Cell.is_adjacent(self.bbox[3], cell.bbox[1])
    
    def is_x_adjacent(self, cell):
        return self.is_left_adjacent(cell) or self.is_right_adjacent(cell)
    
    def is_y_adjacent(self, cell):
        return self.is_top_adjacent(cell) or self.is_bottom_adjacent(cell)
    