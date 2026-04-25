class TimeMap:

    def __init__(self):
        self.d : dict[str, list[(int, str)]]= {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.d:
            print(f"Adding tuple {(timestamp,value)} to dict key {key}")
            self.d[key].append((timestamp, value))
        else:
            print(f"Initialising dict {key} for first time")
            self.d[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        print(f"Trying to retrieve key {key} with timestamp <= {timestamp}")
        if key in self.d:
            print(f"Detected {key} in dict")
            n = len(self.d[key])
            lo, hi, iterCount = 0, n-1, 1
            print(f"Initialising binary search on list in dict[{key}], Lo {lo} Hi {hi}")
            while lo <= hi:
                mid = lo + ((hi-lo)//2)
                midTimestamp, midValue = self.d[key][mid]
                print(f"Iter {iterCount} bin-search on dict[{key}] Lo {lo} Mid {mid} MidT {midTimestamp} MidV {midValue} Hi {hi}")
                if midTimestamp == timestamp: # found exact desired
                    print(f"Found exact match")
                    return midValue
                elif midTimestamp < timestamp: # handle case where exactr not in but smaller is 
                    print(f"current mid timestamp less than desired")
                    if mid == n - 1: # rightmost elem
                        print(f"This is the highest timestamp in the list, and happens to be <= the desired still")
                        return midValue
                    rightTimestamp, rightValue = self.d[key][mid+1]
                    if rightTimestamp > timestamp:
                        print(f"saw that the timestamp to the right of mid is too big so mid must be the best")
                        # mid must have the largest timestamp <= desired timestamp so return it
                        return midValue
                    else:
                        print(f"discarding lhs")
                        lo = mid + 1
                elif midTimestamp > timestamp:
                    print(f"discarding rhs")
                    hi = mid - 1
        else:
            print("Didn't find {key} in dict")
            return ""
        return ""