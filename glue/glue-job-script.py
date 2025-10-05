import { S3Client, GetObjectCommand, PutObjectCommand } from "@aws-sdk/client-s3";
import { Readable } from "stream";
import * as readline from "readline";

const s3 = new S3Client({ region: "us-east-1" });

export const handler = async (event) => {
  try {
    const bucket = event.Records[0].s3.bucket.name;
    const key = decodeURIComponent(event.Records[0].s3.object.key.replace(/\+/g, " "));
    const processedBucket = "fantaser-csv-processed-data";

    // Fetch the uploaded CSV
    const getObject = new GetObjectCommand({ Bucket: bucket, Key: key });
    const data = await s3.send(getObject);

    // Read and preprocess the CSV line-by-line
    const stream = data.Body;
    const rl = readline.createInterface({
      input: Readable.from(stream),
      crlfDelay: Infinity,
    });

    let cleaned = [];
    for await (const line of rl) {
      if (line.trim() && !line.startsWith("#")) cleaned.push(line.trim());
    }

    // Store cleaned CSV in processed bucket
    const outputKey = key.replace("raw", "processed");
    const putParams = new PutObjectCommand({
      Bucket: processedBucket,
      Key: outputKey,
      Body: cleaned.join("\n"),
    });

    await s3.send(putParams);
    console.log(`✅ Processed file saved to ${processedBucket}/${outputKey}`);
    return { statusCode: 200, body: "Processing complete" };
  } catch (err) {
    console.error("❌ Error processing CSV:", err);
    throw err;
  }
};
