import fs from "fs/promises"
import fsn from "fs"
import path from "path"

var curret_path = process.cwd();
curret_path = path.resolve(curret_path, "..")
let files = fsn.readdirSync(curret_path);
const ignore_files = [".gitignore", ".index.html", ".git", "README.md", "package.json"]
const ignore_format = ["cpp","c","java","py","ipynb"]
const delete_formats = ["class","exe"]

for (let i = 0; i < files.length; i++) {
    let filename = files[i];
    let type = filename.split(".")[filename.split(".").length - 1]
    if (delete_formats.includes(type)&&filename.split(".").length > 1) {
        console.log("deleting", filename)
        fs.unlink(path.resolve(curret_path, filename))
    }
    else {
        try {
            if (!ignore_files.includes(filename) &&!ignore_format.includes(type) && filename.split(".").length > 1) {
                if (fsn.existsSync(path.join(curret_path, type))) {
                    fs.rename(path.join(curret_path, filename), path.join(curret_path, type, filename));
                } else {
                    await fs.mkdir(path.join(curret_path, type));
                    fs.rename(path.join(curret_path, filename), path.join(curret_path, type, filename));
                }
            }
        } catch (error) {
            console.log(`Can't change `, filename)
            // console.log(error)
        }
    }
}
