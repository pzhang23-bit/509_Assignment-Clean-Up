# Grid World Visualization - part 1 and 2

## 1. Problem Description
### This program visualizes robot positions in a **10x10 Grid World**.  
## It allows you to:
- Display robot locations on a 2D grid using red dots
- Label each robot with an index
- Update robot positions based on actions (`up`, `down`, `left`, `right`)
- Visualize the grid **before and after moving robots**

## The grid coordinates start at `(0,0)` in the top-left corner, and row indices increase downward.

---

## 2. How to Run the Solution

### Dependencies
- Python 3.6+
- NumPy (`pip install numpy`)
- Matplotlib (`pip install matplotlib`)

### The program will:
1. Show the grid **before moving** the robots  
2. Apply the specified actions to each robot  
3. Show the grid **after moving** the robots  

---

## 3. Associate Explanation (Approach)

### Step 1: Display function
- `display_grid(locations, title)` plots each robot as a red dot  
- Adds text labels for robot indices  
- Sets grid size and inverts y-axis to match conventional top-left origin

### Step 2: Update function
- `update_location(current_location, action)` moves robots according to:
  - `"up"` → decrease row index
  - `"down"` → increase row index
  - `"left"` → decrease column index
  - `"right"` → increase column index
- Movement is bounded within the 10x10 grid

### Step 3: Visualization
- Original robot locations are displayed first  
- Updated positions after applying actions are displayed next

#### This approach provides a **clear visual understanding** of robot movements in a grid environment.

---

## 4. Sample Input / Output

### Input
- locations = np.array([[0,0],[5,5],[9,9],[3,7]])
- actions = ["up","left","down","right"]

