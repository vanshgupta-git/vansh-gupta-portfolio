const { MongoClient } = require('mongodb');

// MongoDB URI and Database/Collection Names
const uri = "mongodb+srv://akadityakumar421:*****@cluster0.6sivg.mongodb.net/";
const dbName = "userDB";
const collectionName = "users";

async function aggregateUserData() {
    const client = new MongoClient(uri);

    try {
        // Connect to the MongoDB server
        await client.connect();
        console.log("Connected to MongoDB");

        const db = client.db(dbName);
        const collection = db.collection(collectionName);

        // Aggregation Pipeline
        const pipeline = [
            {
                $group: {
                    _id: "$city",
                    averageAge: { $avg: "$age" },
                    userCount: { $sum: 1 }
                }
            },
            { $sort: { averageAge: -1 } }
        ];

        // Execute the aggregation pipeline
        const result = await collection.aggregate(pipeline).toArray();

        console.log("Aggregation Result:");
        console.log(result);
    } catch (err) {
        console.error("Error performing aggregation:", err);
    } finally {
        // Close the connection
        await client.close();
        console.log("MongoDB connection closed");
    }
}

// Run the aggregation function
aggregateUserData();
