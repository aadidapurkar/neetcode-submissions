class Solution:

    def encode(self, strs: List[str]) -> str:
        res, n, charCounts = "", len(strs), ""
        for w in strs:
            res += w
            charCounts += str(len(w)) + " "
       
        res += "{META}"
        res += str(n)
        res += "_"
        res += str(charCounts)
        print(f"Encode n {n} \n res {res} \n charCounts {charCounts} \n")
        return res
    def decode(self, s: str) -> List[str]:
        data, metadata = "", ""
        for i in range(len(s)):
            if i < 5:
                pass
            past6Splice = s[(i-5):i+1]
            if past6Splice == "{META}":
                data = s[0:i-5]
                metadata = s[i+1:]
        print(f"Decode data{data} metadata {metadata}")
        parsedMetadata = {}
        idxEndNumStrs = -1
        for i, c in enumerate(metadata):
            if c == "_":
                idxEndNumStrs = i - 1
        print(f"DEBUG idxEndNumStrs {idxEndNumStrs}")
        parsedMetadata["numStrs"] = int(metadata[0:idxEndNumStrs+1])
        parsedMetadata["charCounts"] = metadata[idxEndNumStrs+2:].split(" ")
        parsedMetadata["charCounts"].pop(-1)
        for i, s in enumerate(parsedMetadata["charCounts"]):
            tmp = s
            print(f"DEBUG TMP {tmp}")
            parsedMetadata["charCounts"][i] = int(tmp)
        print(f"Parsed metadata {parsedMetadata}")

        currIdx, res = 0, []
        for i in range(parsedMetadata["numStrs"]):
            print(f"appending a word")
            count = parsedMetadata["charCounts"][i]
            res.append(data[currIdx:currIdx+count])
            currIdx += count

        print(f"Res {res}")
        return res
