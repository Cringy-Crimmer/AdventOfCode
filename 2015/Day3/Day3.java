package Day3;

import java.util.HashSet;
import java.util.Set;
import java.nio.file.Path;
import java.io.IOException;
import java.nio.file.Files;


public class Day3 {
    public static long createHash(long a, long b){
        long retVal= (a << 32) | (b & 0xFFFFFFFFL);
        return retVal;
    }

    public static long[] unHash(long hash){
        long a = hash>>32;
        long b = (hash& 0xFFFFFFFFL);
        long[] retVal = {a, b};
        return retVal;
    }
    public static void main(String[] args) throws IOException {
        int turn=0;
        long[][] santasLoc = {{0,0},{0,0}};

        Set<Long> houseHash = new HashSet<>();
        char[] inp = Files.readString(Path.of("input.txt")).toCharArray();
        for(char c:inp){
            if(c=='^'){
                santasLoc[turn][1]+=1;
            }else if(c=='v'){
                santasLoc[turn][1]-=1;
            }else if(c=='>'){
                santasLoc[turn][0]+=1;
            }else if(c=='<'){
                santasLoc[turn][0]-=1;
            }
            houseHash.add(createHash(santasLoc[turn][0], santasLoc[turn][1]));
            turn=(turn+1)%2;
        }
        System.out.println(houseHash.size());

    }
}
