
Optimal.py
100%
def optimal(pages, frame_size):
    frames = []

    hits = 0
    faults = 0

    print("\n========== OPTIMAL ALGORITHM ==========")
    print(f"{'Page':<10}{'Frames':<25}{'Status'}")
    print("-" * 50)

    for i in range(len(pages)):
        page = pages[i]

        # Check if the page is already in memory
        if page in frames:
            status = "HIT"
            hits += 1

        else:
            status = "FAULT"
            faults += 1

            # Add page if there is an empty frame
            if len(frames) < frame_size:
                frames.append(page)

            else:
                # Look at future page references
                future_pages = pages[i + 1:]

                next_uses = []

                for frame in frames:

                    if frame in future_pages:
                        # Find its next future use
                        next_uses.append(
                            future_pages.index(frame)
                        )
                    else:
                        # Page will never be used again
                        next_uses.append(float('inf'))

                # Find the page used farthest in the future
                replace_index = next_uses.index(max(next_uses))

                # Replace that page
                frames[replace_index] = page

        # Display current frame contents
        print(f"{page:<10}{str(frames):<25}{status}")

    print("-" * 50)
    print("Total Hits  :", hits)
    print("Total Faults:", faults)

    # Return results for other Python files
    return hits, faults, frames
Displaying Optimal.py.
