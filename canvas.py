import json
from data import *

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
CANVAS_API_BASE_URL = os.getenv("CANVAS_API_BASE_URL")
CANVAS_API_TOKEN = os.getenv("CANVAS_API_TOKEN")

if not CANVAS_API_BASE_URL or not CANVAS_API_TOKEN:
    raise ValueError("CANVAS_API_BASE_URL and CANVAS_API_TOKEN must be set in your .env file")

# --- Global Headers for Authentication ---
headers = {
    "Authorization": f"Bearer {CANVAS_API_TOKEN}",
    "Content-Type": "application/json"
}

# --- Diagnostic function (from previous code, useful for initial check) ---
def get_current_user_profile():
    USER_PROFILE_ENDPOINT = f"{CANVAS_API_BASE_URL}/api/v1/users/self"
    print(f"\n--- Testing base URL with User Profile Endpoint ---")
    print(f"DEBUG: Attempting to GET from URL: {USER_PROFILE_ENDPOINT}")
    try:
        response = requests.get(USER_PROFILE_ENDPOINT, headers=headers, timeout=10)
        response.raise_for_status()
        user_data = response.json()
        print("SUCCESS: Successfully fetched user profile!")
        print(f"  User ID: {user_data.get('id')}")
        print(f"  Name: {user_data.get('name')}")
        return user_data
    except requests.exceptions.HTTPError as errh:
        print(f"FAILURE: HTTP Error fetching user profile: {errh}")
        print(f"  Response Body: {errh.response.text}")
    except requests.exceptions.RequestException as err:
        print(f"FAILURE: Request Error fetching user profile: {err}")
    return None

# --- REVISED FUNCTION: Get All Upcoming Assignments ---
def get_all_upcoming_assignments():
    """
    Fetches all upcoming assignments from the user's Canvas 'Todo' list.
    Handles pagination.

    Returns:
        list[dict]: A list of dictionaries, each representing an upcoming assignment.
    """
    all_todo_items = []
    # per_page can go up to 100
    current_url = f"{CANVAS_API_BASE_URL}/api/v1/users/self/todo?per_page=100&include[]=course"

    print(f"\n--- Fetching All Upcoming Assignments and Events ---")

    while current_url:
        print(f"DEBUG: Fetching from: {current_url}")
        try:
            response = requests.get(current_url, headers=headers, timeout=15)
            response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)
            
            data = response.json()
            
            # --- DEBUG: Print raw data from the API response ---
            print(f"DEBUG: Raw API response data (first 3 items if many): {json.dumps(data[:3], indent=2)}") 
            # ---------------------------------------------------

            all_todo_items.extend(data)

            # Extract the next page URL from the Link header
            link_header = response.headers.get('Link')
            next_url = None
            if link_header:
                match = re.search(r'<([^>]+)>; rel="next"', link_header)
                if match:
                    next_url = match.group(1)
            
            current_url = next_url

        except requests.exceptions.HTTPError as errh:
            print(f"HTTP Error while fetching todo items: {errh}")
            print(f"Response Body: {errh.response.text}")
            break
        except requests.exceptions.RequestException as err:
            print(f"Request Error while fetching todo items: {err}")
            break
    
    print(f"\nDEBUG: Total items collected from /todo endpoint (before filtering): {len(all_todo_items)}")

    # Filter for assignments that are truly in the future
    upcoming_assignments = []
    
    # Use timezone-aware datetime.now(datetime.UTC) for current time
    now_utc = datetime.datetime.now(datetime.timezone.utc)

    for item in all_todo_items:
        # Check if the item contains an 'assignment' object, regardless of the top-level 'type'
        # This handles 'type: "assignment"' and 'type: "submitting"'
        if item.get('assignment'):
            assignment = item['assignment']
            due_at_str = assignment.get('due_at')

            if due_at_str:
                try:
                    # Canvas typically returns ISO 8601 strings ending in 'Z' (Zulu/UTC)
                    # Python's fromisoformat in 3.11+ handles 'Z' directly.
                    # For older versions, or consistency, replace 'Z' with '+00:00'
                    due_at = datetime.datetime.fromisoformat(due_at_str.replace('Z', '+00:00'))
                    
                    # Ensure the datetime object is timezone-aware for comparison
                    if due_at.tzinfo is None:
                        due_at = due_at.replace(tzinfo=datetime.timezone.utc)

                    # --- DEBUG: Print date comparison details ---
                    print(f"DEBUG: Processing item: '{assignment.get('name')}' (ID: {assignment.get('id')})")
                    print(f"  Raw due_at string:  '{due_at_str}'")
                    print(f"  Parsed due_at (UTC): {due_at}")
                    print(f"  Current UTC time:    {now_utc}")
                    print(f"  Comparison (due_at > now_utc): {due_at > now_utc}")
                    # ------------------------------------------

                    if due_at > now_utc: # Check if the assignment is still due
                        upcoming_assignments.append({
                            'id': assignment.get('id'),
                            'name': assignment.get('name'),
                            'due_at': due_at_str, # Keep the original string as well
                            'due_at_parsed': due_at, # The datetime object
                            'points_possible': assignment.get('points_possible'),
                            'course_id': assignment.get('course_id'),
                            # The todo items also include the course info for convenience
                            'course_name': item.get('course', {}).get('name') or item.get('context_name'), # Use context_name if course object is missing
                            'html_url': assignment.get('html_url')
                        })
                    else:
                        print(f"DEBUG: Skipping '{assignment.get('name')}' (ID: {assignment.get('id')}) as it's already due or in the past.")
                except ValueError:
                    print(f"WARNING: Could not parse due_at '{due_at_str}' for assignment ID {assignment.get('id')}. Skipping.")
            else:
                print(f"DEBUG: Skipping assignment '{assignment.get('name')}' (ID: {assignment.get('id')}) due to missing 'due_at'.")
        else:
            # This catches actual 'event' items or other types if they exist, and logs them
            print(f"DEBUG: Skipping non-assignment related item (Type: {item.get('type', 'N/A')}, Title: {item.get('title', 'N/A')[:50]})")
    
    # Sort by due date, oldest first
    upcoming_assignments.sort(key=lambda x: x['due_at_parsed'])

    print(f"\nFound {len(upcoming_assignments)} upcoming assignments after filtering.")
    return upcoming_assignments

# --- Main execution block for testing ---
if __name__ == "__main__":
    print("Starting Canvas API script to fetch upcoming assignments...")

    user_profile = get_current_user_profile()

    if user_profile:
        upcoming_assignments = get_all_upcoming_assignments()

        if upcoming_assignments:
            print("\n--- Upcoming Assignments ---")
            for i, assignment in enumerate(upcoming_assignments):
                print(f"{i+1}. Course: {assignment['course_name']} (ID: {assignment['course_id']})")
                print(f"   Assignment: {assignment['name']} (ID: {assignment['id']})")
                print(f"   Due: {assignment['due_at_parsed'].astimezone().strftime('%Y-%m-%d %H:%M %Z%z')} (Local Time)") # Convert to local for display
                print(f"   Points: {assignment['points_possible']}")
                print(f"   Link: {assignment['html_url']}")
                print("-" * 30)
        else:
            print("\nNo upcoming assignments found or an error occurred during processing.")
            print("Please check the debug output above for more details, especially 'DEBUG: Raw API response data'.")
    else:
        print("\n--- Initial API access failed. Cannot fetch assignments. ---")

    print("\nScript execution complete.")