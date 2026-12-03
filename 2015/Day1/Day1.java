import java.nio.file.Path;
import java.io.IOException;
import java.nio.file.Files;
public class Day1 {
    public static void main(String[] args)throws IOException {
        int retVal = 0;
        char[] inp = Files.readString(Path.of("input.txt")).toCharArray();
        int basementPos=-1;
        for(int i = 0; i<inp.length;i++){
            if(inp[i]=='('){
                retVal++;
            }else{
                retVal--;
            }
            if(retVal==-1 && basementPos==-1){
                basementPos=i+1;
            }
        }
        System.out.println("Input Floor: " + retVal);
        System.out.println("First basmentPos = "+ basementPos);
    }
}