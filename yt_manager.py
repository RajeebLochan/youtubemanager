import json

def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file, indent=4)

def list_all_videos(videos):
    if not videos:
        print("No videos found.")
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']} - {video['time']}")

def add_video(videos):
    name = input("Enter Video name: ")
    time = input("Enter Video Time: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)
    print("Video added successfully!")

def update_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the number of the video to update: ")) - 1
        if 0 <= index < len(videos):
            name = input("Enter new Video name: ")
            time = input("Enter new Video Time: ")
            videos[index] = {'name': name, 'time': time}
            save_data_helper(videos)
            print("Video updated successfully!")
        else:
            print("Invalid index!")
    except ValueError:
        print("Please enter a valid number.")

def delete_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the number of the video to delete: ")) - 1
        if 0 <= index < len(videos):
            deleted = videos.pop(index)
            save_data_helper(videos)
            print(f"Deleted video: {deleted['name']}")
        else:
            print("Invalid index!")
    except ValueError:
        print("Please enter a valid number.")

def main():
    videos = load_data()
    while True:
        print("\nYouTube Manager | Choose an Option")
        print("1. List all YT Videos")
        print("2. Add a YT Video")
        print("3. Update a YT Video")
        print("4. Delete a YT Video")
        print("5. Exit the App")
        choice = input("Enter the option: ")

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid choice!")

if __name__ == "__main__":
    main()
