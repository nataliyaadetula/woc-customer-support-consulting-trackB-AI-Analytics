-- Ticket volume by channel
SELECT c.Channel_Name, COUNT(t.Ticket_ID) AS Total_Tickets FROM Channels c LEFT JOIN Support_Tickets t ON c.Channel_ID=t.Channel_ID GROUP BY c.Channel_ID ORDER BY Total_Tickets DESC;
-- Average resolution time by channel
SELECT c.Channel_Name, ROUND(AVG(t.Resolution_Time_Hours),2) AS Average_Resolution_Hours FROM Support_Tickets t JOIN Channels c ON t.Channel_ID=c.Channel_ID GROUP BY c.Channel_ID ORDER BY Average_Resolution_Hours DESC;
-- Most common inquiries
SELECT i.Topic_Name, COUNT(*) AS Total_Tickets FROM Support_Tickets t JOIN Inquiry_Topics i ON t.Topic_ID=i.Topic_ID GROUP BY i.Topic_ID ORDER BY Total_Tickets DESC;
-- Satisfaction by channel
SELECT c.Channel_Name, ROUND(AVG(t.Customer_Satisfaction_Score),2) AS Average_Satisfaction FROM Support_Tickets t JOIN Channels c ON t.Channel_ID=c.Channel_ID GROUP BY c.Channel_ID;
-- AI-assisted responses awaiting human review
SELECT Interaction_ID, Ticket_ID FROM Interactions WHERE Response_Type='AI-assisted' AND Human_Reviewed=0;

-- Late fee dispute outcomes
SELECT Fee_Waived, COUNT(*) AS Total_Tickets FROM Support_Tickets t JOIN Inquiry_Topics i ON t.Topic_ID=i.Topic_ID WHERE i.Topic_Name='Late Fee Dispute' GROUP BY Fee_Waived;
