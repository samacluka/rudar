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
        # Create the root table element
        table = Table()
        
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
    



# cells = [{'bbox': [186.20712280273438, 203.2321014404297, 392.5126037597656, 262.0160827636719], 'column_nums': [1], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC235 ', 'spans': []}, {'bbox': [186.20712280273438, 262.181640625, 392.5126037597656, 318.5372314453125], 'column_nums': [1], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC186 ', 'spans': []}, {'bbox': [186.20712280273438, 318.9306640625, 392.5126037597656, 375.2984619140625], 'column_nums': [1], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC227 ', 'spans': []}, {'bbox': [186.20712280273438, 375.1894836425781, 392.5126037597656, 422.7969970703125], 'column_nums': [1], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC156 ', 'spans': []}, {'bbox': [403.7195129394531, 203.2321014404297, 572.48486328125, 262.0160827636719], 'column_nums': [2], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'N/A ', 'spans': []}, {'bbox': [403.7195129394531, 262.181640625, 572.48486328125, 318.5372314453125], 'column_nums': [2], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'N/A ', 'spans': []}, {'bbox': [403.7195129394531, 318.9306640625, 572.48486328125, 375.2984619140625], 'column_nums': [2], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'N/A ', 'spans': []}, {'bbox': [403.7195129394531, 375.1894836425781, 572.48486328125, 422.7969970703125], 'column_nums': [2], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'N/A ', 'spans': []}, {'bbox': [580.6390380859375, 119.59508514404297, 752.9529418945312, 203.18972778320312], 'column_nums': [3], 'row_nums': [2], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'EAST (X) ', 'spans': []}, {'bbox': [580.6390380859375, 203.2321014404297, 752.9529418945312, 262.0160827636719], 'column_nums': [3], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,903 ', 'spans': []}, {'bbox': [580.6390380859375, 262.181640625, 752.9529418945312, 318.5372314453125], 'column_nums': [3], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,670 ', 'spans': []}, {'bbox': [580.6390380859375, 318.9306640625, 752.9529418945312, 375.2984619140625], 'column_nums': [3], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,248 ', 'spans': []}, {'bbox': [580.6390380859375, 375.1894836425781, 752.9529418945312, 422.7969970703125], 'column_nums': [3], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,426 ', 'spans': []}, {'bbox': [749.7469482421875, 119.59508514404297, 938.634033203125, 203.18972778320312], 'column_nums': [4], 'row_nums': [2], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'NORTH \n(Y) ', 'spans': []}, {'bbox': [749.7469482421875, 203.2321014404297, 938.634033203125, 262.0160827636719], 'column_nums': [4], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '(Y) \n1,149,398 ', 'spans': []}, {'bbox': [749.7469482421875, 262.181640625, 938.634033203125, 318.5372314453125], 'column_nums': [4], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,149,404 ', 'spans': []}, {'bbox': [749.7469482421875, 318.9306640625, 938.634033203125, 375.2984619140625], 'column_nums': [4], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,149,197 ', 'spans': []}, {'bbox': [749.7469482421875, 375.1894836425781, 938.634033203125, 422.7969970703125], 'column_nums': [4], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,148,996 ', 'spans': []}, {'bbox': [935.3631591796875, 203.2321014404297, 1048.725830078125, 262.0160827636719], 'column_nums': [5], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '463 ', 'spans': []}, {'bbox': [935.3631591796875, 262.181640625, 1048.725830078125, 318.5372314453125], 'column_nums': [5], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '455 ', 'spans': []}, {'bbox': [935.3631591796875, 318.9306640625, 1048.725830078125, 375.2984619140625], 'column_nums': [5], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '471 ', 'spans': []}, {'bbox': [935.3631591796875, 375.1894836425781, 1048.725830078125, 422.7969970703125], 'column_nums': [5], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '465 ', 'spans': []}, {'bbox': [1053.40478515625, 203.2321014404297, 1149.162353515625, 262.0160827636719], 'column_nums': [6], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [1053.40478515625, 262.181640625, 1149.162353515625, 318.5372314453125], 'column_nums': [6], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [1053.40478515625, 318.9306640625, 1149.162353515625, 375.2984619140625], 'column_nums': [6], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [1053.40478515625, 375.1894836425781, 1149.162353515625, 422.7969970703125], 'column_nums': [6], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [1155.067138671875, 203.2321014404297, 1259.1741943359375, 262.0160827636719], 'column_nums': [7], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [1155.067138671875, 262.181640625, 1259.1741943359375, 318.5372314453125], 'column_nums': [7], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [1155.067138671875, 318.9306640625, 1259.1741943359375, 375.2984619140625], 'column_nums': [7], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [1155.067138671875, 375.1894836425781, 1259.1741943359375, 422.7969970703125], 'column_nums': [7], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [1231.5587158203125, 203.2321014404297, 1371.3681640625, 262.0160827636719], 'column_nums': [8], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '60 \n ', 'spans': []}, {'bbox': [1231.5587158203125, 262.181640625, 1371.3681640625, 318.5372314453125], 'column_nums': [8], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '93 \n ', 'spans': []}, {'bbox': [1231.5587158203125, 318.9306640625, 1371.3681640625, 375.2984619140625], 'column_nums': [8], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '90 \n ', 'spans': []}, {'bbox': [1231.5587158203125, 375.1894836425781, 1371.3681640625, 422.7969970703125], 'column_nums': [8], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '99 \n ', 'spans': []}, {'bbox': [1401.3121337890625, 59.02569580078125, 1632.3321533203125, 120.96575164794922], 'column_nums': [9], 'row_nums': [1], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'DRILLHOLE ', 'spans': []}, {'bbox': [1401.3121337890625, 119.59508514404297, 1632.3321533203125, 203.18972778320312], 'column_nums': [9], 'row_nums': [2], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'DRILLHOLE \nID ', 'spans': []}, {'bbox': [1401.3121337890625, 203.2321014404297, 1632.3321533203125, 262.0160827636719], 'column_nums': [9], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC21-007 ', 'spans': []}, {'bbox': [1401.3121337890625, 262.181640625, 1632.3321533203125, 318.5372314453125], 'column_nums': [9], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC22-001 ', 'spans': []}, {'bbox': [1401.3121337890625, 318.9306640625, 1632.3321533203125, 375.2984619140625], 'column_nums': [9], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC22-002 ', 'spans': []}, {'bbox': [1401.3121337890625, 375.1894836425781, 1632.3321533203125, 422.7969970703125], 'column_nums': [9], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'MRC22-003 ', 'spans': []}, {'bbox': [1637.58935546875, 119.59508514404297, 1824.09912109375, 203.18972778320312], 'column_nums': [10], 'row_nums': [2], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'EAST (X) ', 'spans': []}, {'bbox': [1637.58935546875, 203.2321014404297, 1824.09912109375, 262.0160827636719], 'column_nums': [10], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,904 ', 'spans': []}, {'bbox': [1637.58935546875, 262.181640625, 1824.09912109375, 318.5372314453125], 'column_nums': [10], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,673 ', 'spans': []}, {'bbox': [1637.58935546875, 318.9306640625, 1824.09912109375, 375.2984619140625], 'column_nums': [10], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,248 ', 'spans': []}, {'bbox': [1637.58935546875, 375.1894836425781, 1824.09912109375, 422.7969970703125], 'column_nums': [10], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '413,427 ', 'spans': []}, {'bbox': [1818.75732421875, 119.59508514404297, 2036.1064453125, 203.18972778320312], 'column_nums': [11], 'row_nums': [2], 'column header': True, 'subcell': False, 'projected row header': False, 'cell text': 'NORTH (Y) ', 'spans': []}, {'bbox': [1818.75732421875, 203.2321014404297, 2036.1064453125, 262.0160827636719], 'column_nums': [11], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,149,399 ', 'spans': []}, {'bbox': [1818.75732421875, 262.181640625, 2036.1064453125, 318.5372314453125], 'column_nums': [11], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,149,401 ', 'spans': []}, {'bbox': [1818.75732421875, 318.9306640625, 2036.1064453125, 375.2984619140625], 'column_nums': [11], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,149,197 ', 'spans': []}, {'bbox': [1818.75732421875, 375.1894836425781, 2036.1064453125, 422.7969970703125], 'column_nums': [11], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '1,148,993 ', 'spans': []}, {'bbox': [2041.5755615234375, 203.2321014404297, 2155.240478515625, 262.0160827636719], 'column_nums': [12], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '463 ', 'spans': []}, {'bbox': [2041.5755615234375, 262.181640625, 2155.240478515625, 318.5372314453125], 'column_nums': [12], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '455 ', 'spans': []}, {'bbox': [2041.5755615234375, 318.9306640625, 2155.240478515625, 375.2984619140625], 'column_nums': [12], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '472 ', 'spans': []}, {'bbox': [2041.5755615234375, 375.1894836425781, 2155.240478515625, 422.7969970703125], 'column_nums': [12], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '465 ', 'spans': []}, {'bbox': [2156.93603515625, 203.2321014404297, 2255.525634765625, 262.0160827636719], 'column_nums': [13], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [2156.93603515625, 262.181640625, 2255.525634765625, 318.5372314453125], 'column_nums': [13], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [2156.93603515625, 318.9306640625, 2255.525634765625, 375.2984619140625], 'column_nums': [13], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [2156.93603515625, 375.1894836425781, 2255.525634765625, 422.7969970703125], 'column_nums': [13], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '-60 ', 'spans': []}, {'bbox': [2256.729736328125, 203.2321014404297, 2364.7509765625, 262.0160827636719], 'column_nums': [14], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [2256.729736328125, 262.181640625, 2364.7509765625, 318.5372314453125], 'column_nums': [14], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [2256.729736328125, 318.9306640625, 2364.7509765625, 375.2984619140625], 'column_nums': [14], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [2256.729736328125, 375.1894836425781, 2364.7509765625, 422.7969970703125], 'column_nums': [14], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '270 ', 'spans': []}, {'bbox': [2363.133056640625, 203.2321014404297, 2500.3740234375, 262.0160827636719], 'column_nums': [15], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '100 ', 'spans': []}, {'bbox': [2363.133056640625, 262.181640625, 2500.3740234375, 318.5372314453125], 'column_nums': [15], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '120 ', 'spans': []}, {'bbox': [2363.133056640625, 318.9306640625, 2500.3740234375, 375.2984619140625], 'column_nums': [15], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '90 ', 'spans': []}, {'bbox': [2363.133056640625, 375.1894836425781, 2500.3740234375, 422.7969970703125], 'column_nums': [15], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': '95 ', 'spans': []}, {'bbox': [2502.3095703125, 203.2321014404297, 2747.691162109375, 262.0160827636719], 'column_nums': [16], 'row_nums': [3], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'Yes ', 'spans': []}, {'bbox': [2502.3095703125, 262.181640625, 2747.691162109375, 318.5372314453125], 'column_nums': [16], 'row_nums': [4], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'Yes ', 'spans': []}, {'bbox': [2502.3095703125, 318.9306640625, 2747.691162109375, 375.2984619140625], 'column_nums': [16], 'row_nums': [5], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'Yes ', 'spans': []}, {'bbox': [2502.3095703125, 375.1894836425781, 2747.691162109375, 422.7969970703125], 'column_nums': [16], 'row_nums': [6], 'column header': False, 'subcell': False, 'projected row header': False, 'cell text': 'Yes ', 'spans': []}, {'bbox': [2502.3095703125, 10.653948783874512, 2747.691162109375, 203.18972778320312], 'column_nums': [16], 'row_nums': [0, 1, 2], 'column header': True, 'projected row header': False, 'cell text': 'RESULTS \nCOMPARABLE ', 'spans': []}, {'bbox': [580.6390380859375, 59.02569580078125, 938.634033203125, 120.96575164794922], 'column_nums': [3, 4], 'row_nums': [1], 'column header': True, 'projected row header': False, 'cell text': 'UTM ZONE 29N ', 'spans': []}, {'bbox': [0.10363014042377472, 10.653948783874512, 186.33851623535156, 203.18972778320312], 'column_nums': [0], 'row_nums': [0, 1, 2], 'column header': True, 'projected row header': False, 'cell text': 'DEPOSIT ', 'spans': []}, {'bbox': [0.10363014042377472, 203.2321014404297, 186.33851623535156, 422.7969970703125], 'column_nums': [0], 'row_nums': [3, 4, 5, 6], 'column header': False, 'projected row header': False, 'cell text': 'Mansounia ', 'spans': []}, {'bbox': [186.20712280273438, 59.02569580078125, 392.5126037597656, 203.18972778320312], 'column_nums': [1], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'DRILLHOLE \nID ', 'spans': []}, {'bbox': [0.10363014042377472, 10.653948783874512, 1371.3681640625, 59.31632995605469], 'column_nums': [0, 1, 2, 3, 4, 5, 6, 7, 8], 'row_nums': [0], 'column header': True, 'projected row header': False, 'cell text': 'ORIGINAL BUREY DRILLING \n ', 'spans': []}, {'bbox': [2363.133056640625, 59.02569580078125, 2500.3740234375, 203.18972778320312], 'column_nums': [15], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'EOH \n(m) ', 'spans': []}, {'bbox': [935.3631591796875, 59.02569580078125, 1048.725830078125, 203.18972778320312], 'column_nums': [5], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'ELEV \n(Z) ', 'spans': []}, {'bbox': [1231.5587158203125, 59.02569580078125, 1371.3681640625, 203.18972778320312], 'column_nums': [8], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'EOH \n(m) \n \n ', 'spans': []}, {'bbox': [2156.93603515625, 59.02569580078125, 2255.525634765625, 203.18972778320312], 'column_nums': [13], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'DIP \n(°) ', 'spans': []}, {'bbox': [1401.3121337890625, 10.653948783874512, 2500.3740234375, 59.31632995605469], 'column_nums': [9, 10, 11, 12, 13, 14, 15], 'row_nums': [0], 'column header': True, 'projected row header': False, 'cell text': 'SMG TWIN DRILLING ', 'spans': []}, {'bbox': [1053.40478515625, 59.02569580078125, 1149.162353515625, 203.18972778320312], 'column_nums': [6], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'DIP \n(°) ', 'spans': []}, {'bbox': [2256.729736328125, 59.02569580078125, 2364.7509765625, 203.18972778320312], 'column_nums': [14], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'AZ \n(°) ', 'spans': []}, {'bbox': [1637.58935546875, 59.02569580078125, 2036.1064453125, 120.96575164794922], 'column_nums': [10, 11], 'row_nums': [1], 'column header': True, 'projected row header': False, 'cell text': 'UTM ZONE 29N ', 'spans': []}, {'bbox': [403.7195129394531, 59.02569580078125, 572.48486328125, 203.18972778320312], 'column_nums': [2], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'DATE \nDRILLED ', 'spans': []}, {'bbox': [1155.067138671875, 10.653948783874512, 1259.1741943359375, 203.18972778320312], 'column_nums': [7], 'row_nums': [0, 1, 2], 'column header': True, 'projected row header': False, 'cell text': 'AZ \n(°) ', 'spans': []}, {'bbox': [2041.5755615234375, 59.02569580078125, 2155.240478515625, 203.18972778320312], 'column_nums': [12], 'row_nums': [1, 2], 'column header': True, 'projected row header': False, 'cell text': 'ELEV \n(Z) ', 'spans': []}]
# table = TableGraph(cells)
# print()
# print(table.to_html())
# print()