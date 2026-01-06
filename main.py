import json
from venv import logger
from fastapi import Depends, FastAPI
import uvicorn


app = FastAPI(title="Inventory Assessment", version="1.0.0")


def get_file():
    with open("state.json", "r") as f:
        return json.load(f)


def write_file(data):
    with open("state.json", "w") as f:
        json.dump(data, f, indent=4)


@app.get("/")
def app_root():
    return {"message": "Welcome to Inventory Assessment!"}


@app.post("/location")
def create_location(location: str, data=Depends(get_file)):
    print(data)
    if data.get(location) is not None:
        return {"message": f"Location '{location}' already exists."}
    else:
        data[location] = {}
        write_file(data)
        return {"message": f"Location '{location}' created successfully."}


@app.delete("/location")
def delete_location(location: str, data=Depends(get_file)):
    if data.get(location) is not None:
        del data[location]
        write_file(data)
        return {"message": f"Location '{location}' deleted successfully."}
    else:
        return {"message": f"Location '{location}' does not exist."}


@app.post("/inventory/{location_id}/{item}/{quantity}")
def add_inventory(location_id: str, item: str, quantity: int, data=Depends(get_file)):
    location = data.get(location_id)
    if location is not None:
        location[item] = location.get(item, 0) + quantity
        write_file(data)
        return {
            "message": f"Added {quantity} of {item} to location {location_id}. Total is now {location[item]}."
        }
    else:
        return {"message": f"Location '{location_id}' does not exist."}


@app.delete("/inventory/{location_id}/{item}/{quantity}")
def delete_inventory(
    location_id: str, item: str, quantity: int, data=Depends(get_file)
):
    location = data.get(location_id)
    if location is not None:
        if location.get(item) is not None:
            current_value = location.get(item, 0) - quantity
            if current_value < 0:
                return {
                    "message": f"Insufficient quantity of item {item} in location {location_id} (has{location.get(item, 0)})"
                }
            location[item] = location.get(item, 0) - quantity
            write_file(data)
            return {
                "message": f"Deleted {quantity} of {item} from location {location_id}. Total is now {location[item]}."
            }
        else:
            return {
                "message": f"Item '{item}' does not exist in location '{location_id}'."
            }
    else:
        return {"message": f"Location '{location_id}' does not exist."}


@app.post("/inventory/transfer/{src_location_id}/{dest_location_id}/{item}/{quantity}")
def transfer_inventory(
    src_location_id: str,
    dest_location_id: str,
    item: str,
    quantity: int,
    data=Depends(get_file),
):
    src_location = data.get(src_location_id)
    dest_location = data.get(dest_location_id)
    if src_location is None:
        return {"message": f"Source location '{src_location_id}' does not exist."}
    if dest_location is None:
        return {"message": f"Destination location '{dest_location_id}' does not exist."}
    if src_location.get(item) is None or src_location.get(item, 0) < quantity:
        return {
            "message": f"Insufficient quantity of item '{item}' in source location '{src_location_id}'."
        }
    src_location[item] = src_location.get(item, 0) - quantity
    dest_location[item] = dest_location.get(item, 0) + quantity
    write_file(data)
    return {
        "message": f"Transferred {quantity} of {item} from location {src_location_id} to location {dest_location_id}."
    }


@app.get("/inventory/{location_id}")
def get_inventory(location_id: str, item: str, data=Depends(get_file)):
    location = data.get(location_id)
    if location is not None:
        if location.get(item) is not None:
            return {
                "message": f"Location '{location_id}' has {location.get(item, 0)} of item '{item}'."
            }
        else:
            return {
                "message": f"Item '{item}' does not exist in location '{location_id}'."
            }
    else:
        return {"message": f"Location '{location_id}' does not exist."}


if __name__ == "__main__":
    try:
        uvicorn.run("main:app", host="127.0.0.1", port=3000, reload=True)

    except Exception as e:
        logger.exception("Failed to start app: %s", e)
