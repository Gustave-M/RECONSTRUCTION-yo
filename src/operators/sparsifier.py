class Sparsifier():
    """
    Abstract base class for defining common transformation operations.
    Subclasses must implement transform and transposed_transform methods.
    """
    
    # @abstractmethod
    def transform(self, x, *args, **kwargs):
        pass
    
    # @abstractmethod
    def transposed_transform(self, x, *args, **kwargs):
        pass
    
    # @abstractmethod
    def transform_abs(self, x, *args, **kwargs):
        pass
    
    # @abstractmethod
    def transposed_transform_abs(self, x, *args, **kwargs):
        pass
