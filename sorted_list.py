from mrjob.job import MRJob
from mrjob.step import MRStep
from datetime import datetime

class NigeriaTerritoryRegains(MRJob):

    def mapper(self, _, line):
        # Split the CSV line into fields
        fields = line.strip().split(',')
        
        # Extract relevant fields
        event_date = fields[0]  # Date in m/d/yy format
        location = fields[2]    # Location
        event_type = fields[4]  # Event type
        
        # Check if the event type contains "regains"
        if "regains" in event_type.lower():
            # Convert the date to yyyy-mm-dd format
            try:
                date_obj = datetime.strptime(event_date, "%m/%d/%y")
                formatted_date = date_obj.strftime("%Y-%m-%d")
                yield location, formatted_date
            except ValueError:
                # Skip invalid dates
                pass

    def reducer(self, location, dates):
        # Collect all dates for the location and sort them
        sorted_dates = sorted(dates)
        yield location, sorted_dates

    def steps(self):
        return [
            MRStep(mapper=self.mapper, reducer=self.reducer)
        ]

if __name__ == '__main__':
    NigeriaTerritoryRegains.run()