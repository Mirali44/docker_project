from fastapi import FastAPI
from datetime import datetime
import uvicorn

app = FastAPI(title="Date API", description="Returns current time with even/odd indicator")

@app.get("/date")
def get_date():
    # Get current time
    now = datetime.now()
    
    # Format time as HH:MM:SS
    time_str = now.strftime("%H:%M:%S")
    
    # Check if seconds is even or odd
    seconds = now.second
    even_odd = "EVEN" if seconds % 2 == 0 else "ODD"
    
    # Return the formatted response
    return f"{time_str} {even_odd}"

if __name__ == '__main__':
    # Run the FastAPI app with uvicorn
    uvicorn.run(app, host='0.0.0.0', port=80)